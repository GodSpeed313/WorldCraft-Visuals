"""
IMP-001 M2 harness: dry-run and the single guarded attempt. Standard library only.

    python -m proposer.m2_harness dry-run
    python -m proposer.m2_harness run --authorization-ref "<operator act reference>"

`--milestone {m2,m3}` selects a COMMITTED configuration and is an option of each subcommand, after the
subcommand name: `dry-run --milestone m3`, `run --authorization-ref X --milestone m3`. The default is m2.
m3 is generation-locked: `run` stops on the lock as its first action, while `dry-run` is unaffected. No option can
set or override anything inside a configuration.

Constructing this file authorizes NEITHER command. `dry-run` makes one live token-count
request and `run` makes a paid generation request; each needs its own operator authorization.
There is no flag for the evidence root, no way to release or reset a reservation, and no
resume or retry of an existing reservation.

Order of a `run` (everything before step 7 can fail without consuming the milestone; a configured generation
lock stops the run before step 1):
  1 verify evidence root  2 milestone still open  3 pair + authorization reference
  4 build packet + request, check pre-declared packet and request-body hashes  5 count tokens
  6 spending guard and, where configured, the input-token headroom check (both fail closed)  7 CREATE THE RESERVATION  8 write packet/request evidence
  9 send (A2 retry policy)  10 raw response  11 run record  12 PENDING billing addendum
  13 validate, verdicts, review files.
The run record is written before the proposer's OUTPUT is parsed. Transport-level stream
assembly (needed to know whether the response is complete) precedes it; checking the
output text against REQ-001 follows it.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from decimal import Decimal
from pathlib import Path
from typing import Callable, Optional

from fusion_synthesis.loader import read_json
from fusion_synthesis.schema import parse_character
from proposer.m2_config import (API_KEY_ENV_VAR, COMMITTED_CONFIG, COMMITTED_CONFIGS, HARNESS_VERSION, M2Config,
                                RETRY_POLICY_DECLARATION, roots_overlap)
from proposer.m2_evidence import EvidenceError, EvidenceStore, sha256_hex, verify_root
from proposer.m2_provider import (COMPLETE, CountTokensStop, StreamIncomplete, count_input_tokens, default_connection_factory,
                                  message_text, parse_event_stream, send_generation, utc_now)
from proposer.m2_request import SpendGuardError, build_request, cost_report, enforce_spend_guard
from proposer.m2_validate import CONTRACTS, VALID, assess_reproducibility, validate_output
from proposer.packet import CHARACTER_DIR, REPO_ROOT, SCHEMA_PATH, build_packet

RUN_RECORD = "M2_RUN_RECORD.json"
BILLING_ADDENDUM = "M2_BILLING_ADDENDUM.json"


class HarnessStop(RuntimeError):
    """A pre-reservation guard stopped the run. The milestone is still open."""


# --- helpers ------------------------------------------------------------------

def _assert_unlocked(cfg: M2Config) -> None:
    """AUTH-021 R4. The FIRST action of dry_run and run: nothing else happens under a locked configuration."""
    if cfg.execution_locked:
        raise HarnessStop(f"{cfg.milestone_label} is execution-locked in its committed configuration; "
                          "lifting the lock needs a reviewed code change under a separate authorization")


def _assert_generation_unlocked(cfg: M2Config) -> None:
    """AUTH-022. The FIRST action of run (never of dry_run): a generation-locked configuration cannot transmit."""
    if cfg.generation_locked:
        raise HarnessStop(f"{cfg.milestone_label} is generation-locked in its committed configuration; "
                          "clearing the generation lock needs a reviewed code change under a separate authorization")


def _input_headroom(cfg: M2Config, counted_input) -> Optional[dict]:
    """AUTH-022. factor x counted input x input rate + max_tokens x output rate, against the spend cap. None when not configured."""
    if cfg.input_token_headroom_factor is None:
        return None
    bound = None
    if isinstance(counted_input, int) and not isinstance(counted_input, bool) and counted_input >= 0 \
            and cfg.rates.input_per_mtok is not None and cfg.rates.output_per_mtok is not None:
        bound = (cfg.input_token_headroom_factor * Decimal(counted_input) * cfg.rates.input_per_mtok
                 + Decimal(cfg.max_tokens) * cfg.rates.output_per_mtok) / Decimal(1_000_000)
    return {"factor": str(cfg.input_token_headroom_factor), "counted_input_tokens": counted_input,
            "bound_usd": None if bound is None else str(bound), "cap_usd": str(cfg.spend_cap_usd),
            "passed": bound is not None and bound <= cfg.spend_cap_usd}


def _tokens(value) -> Optional[int]:
    """A non-negative integer token count, or None. Booleans, floats, strings and negatives are not counts."""
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def _final_output_tokens(raw: bytes) -> Optional[int]:
    """The output count from the stream's last message_delta that carries usage. None when it is absent or malformed.

    message_start carries only a placeholder output count, so a stream that never reports a final one has no usable usage.
    """
    found = None
    for line in raw.decode("utf-8", "replace").splitlines():
        if not line.startswith("data:"):
            continue
        try:
            event = json.loads(line[5:])
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "message_delta" and isinstance(event.get("usage"), dict):
            found = _tokens(event["usage"].get("output_tokens"))
    return found


def _charge(other: M2Config, repo_root) -> dict:
    """AUTH-026. What one earlier try counts against the shared budget, recomputed from its evidence.

    Evidence that is missing, unreadable, or does not agree with its own reservation or configuration stops the run.
    A try that did not complete, or whose reported usage is missing, malformed or implausible, is charged at its
    reserved maximum. Only complete, well-formed, consistent usage is charged at its calculated cost.
    """
    root, prefix, label = verify_root(other.evidence_root, repo_root), other.file_prefix, other.milestone_label
    reservation_path, record_path = root / f"{prefix}RESERVATION.json", root / f"{prefix}RUN_RECORD.json"
    if not reservation_path.is_file() or not record_path.is_file():
        raise HarnessStop(f"{label} has not finished; tries run in order, one at a time")
    try:
        reservation_bytes = reservation_path.read_bytes()
        reservation, record = json.loads(reservation_bytes), json.loads(record_path.read_bytes())
        counted = _tokens(reservation["spend_guard"]["counted_input_tokens"])
        headroom = _input_headroom(other, counted)
        usage = record["usage"]
        agreement = {
            "milestone": reservation["milestone"] == record["milestone"] == label,
            "reservation id": reservation["reservation_id"] == record["reservation"]["id"],
            "reservation hash": sha256_hex(reservation_bytes) == record["reservation"]["sha256"],
            "packet": reservation["packet_sha256"] == record["packet_sha256"] == other.expected_packet_sha256,
            "request": reservation["request_body_sha256"] == record["request_body_sha256"] == other.expected_request_body_sha256,
            "model": reservation["model_id"] == record["model_id"] == other.model,
            "output limit": reservation["max_tokens"] == record["request_parameters"]["max_tokens"] == other.max_tokens,
            "token count": counted is not None and counted == record["token_count"]["input_tokens"],
            "maximum cost": headroom is not None and headroom["passed"] and headroom == reservation["input_headroom"],
            "usage": (usage or {}).get("input_tokens") == record["usage_input_tokens"]
                     and (usage or {}).get("output_tokens") == record["usage_output_tokens"],
        }
        status, estimate, raw_sha = record["status"], record["estimated_cost"]["post_response_estimate_usd"], record["raw_response_sha256"]
        raw = (root / f"{prefix}RESPONSE.raw").read_bytes() if raw_sha is not None else None
        agreement["raw response"] = raw is None or sha256_hex(raw) == raw_sha
        if status == COMPLETE:                                       # the whole usage block, input and output, as re-parsed from the raw bytes
            agreement["usage in the raw response"] = raw is not None and \
                json.dumps(parse_event_stream(raw)["usage"] or None, sort_keys=True) == json.dumps(usage, sort_keys=True)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, StreamIncomplete) as exc:
        raise HarnessStop(f"the cost of {label} could not be read ({type(exc).__name__})") from None
    wrong = [name for name, agrees in agreement.items() if not agrees]
    if wrong:
        raise HarnessStop(f"the run record of {label} does not agree with its reservation or configuration ({', '.join(wrong)})")

    ceiling = Decimal(headroom["bound_usd"])

    def maximum(reason: str) -> dict:
        return {"charged_usd": str(ceiling), "basis": f"reserved maximum: {reason}"}

    if status != COMPLETE:
        return maximum(f"status {status}")
    reported_in, reported_out = _tokens((usage or {}).get("input_tokens")), _tokens((usage or {}).get("output_tokens"))
    if raw is None or reported_in is None or reported_out is None:
        return maximum("reported usage is missing or malformed")
    if _final_output_tokens(raw) != reported_out:
        return maximum("no valid final output count in the response")
    cost = (Decimal(reported_in) * other.rates.input_per_mtok + Decimal(reported_out) * other.rates.output_per_mtok) / Decimal(1_000_000)
    if reported_out > other.max_tokens or cost > ceiling:
        raise HarnessStop(f"{label} reported usage above its reserved maximum; the budget can no longer be relied on")
    if estimate != str(cost):
        raise HarnessStop(f"the recorded cost of {label} does not match its reported usage")
    factor = other.input_token_headroom_factor
    if reported_out < 1 or not Decimal(counted) / factor <= reported_in <= Decimal(counted) * factor:
        return maximum("reported usage is implausible for this request")
    if any(usage.get(key) not in (None, 0) for key in ("cache_creation_input_tokens", "cache_read_input_tokens")):
        return maximum("reported usage includes cached tokens this request never asked for")
    return {"charged_usd": str(cost), "basis": "reported usage"}


def _budget(cfg: M2Config, headroom: Optional[dict], repo_root, configs=None) -> Optional[dict]:
    """AUTH-026. Spent so far plus this try's maximum possible cost, against the group total. None when not configured."""
    if cfg.budget_group is None:
        return None
    if cfg.budget_total_usd is None or headroom is None or headroom["bound_usd"] is None:
        raise HarnessStop("the shared budget cannot be checked without a total and a maximum possible cost")
    group = [c for c in (configs or COMMITTED_CONFIGS).values() if c.budget_group == cfg.budget_group]
    charges = {c.milestone_label: _charge(c, repo_root) for c in group if c.sequence < cfg.sequence}
    spent = sum((Decimal(c["charged_usd"]) for c in charges.values()), Decimal(0))
    maximum = Decimal(headroom["bound_usd"])
    return {"group": cfg.budget_group, "total_usd": str(cfg.budget_total_usd), "charged": charges,
            "note": "ESTIMATE from reported usage and recorded rates; not a provider-side spending limit",
            "spent_usd": str(spent), "next_maximum_usd": str(maximum), "passed": spent + maximum <= cfg.budget_total_usd}


def _assert_contract_known(cfg: M2Config) -> None:
    """AUTH-021 R6. An unknown contract must never be discovered after money has been spent."""
    if cfg.contract not in CONTRACTS:
        raise HarnessStop(f"unknown output contract {cfg.contract!r}; expected one of {CONTRACTS}")


def _assert_isolated(cfg: M2Config) -> None:
    """AUTH-021 R5. The evidence root may not equal, contain or sit inside another committed milestone's root."""
    for other in COMMITTED_CONFIGS.values():
        if other.milestone_label != cfg.milestone_label and roots_overlap(cfg.evidence_root, other.evidence_root):
            raise HarnessStop(f"evidence root {cfg.evidence_root!r} would overlap the {other.milestone_label} evidence root "
                              f"{other.evidence_root!r}; milestones never share evidence")


def _store(cfg: M2Config, root, api_key: str) -> EvidenceStore:
    return EvidenceStore(root, api_key, file_prefix=cfg.file_prefix, milestone=cfg.milestone_label)


def _identity(cfg: M2Config) -> dict:
    """Keys added to M3 records. Empty for M2, so M2 records stay key-for-key what they were."""
    return {"milestone": cfg.milestone_label, "contract": cfg.contract} if cfg.record_milestone_identity else {}


def _stamp(now: Callable) -> str:
    return now().replace(":", "").replace(".", "")


def git_info(repo_root) -> dict:
    def git(*args):
        return subprocess.run(["git", *args], cwd=str(repo_root), capture_output=True, text=True, timeout=30)
    try:
        head = git("rev-parse", "HEAD")
        dirty = git("status", "--porcelain", "--untracked-files=no")
        if head.returncode != 0 or dirty.returncode != 0:
            return {"commit": None, "tracked_tree_dirty": None}
        return {"commit": head.stdout.strip() or None, "tracked_tree_dirty": bool(dirty.stdout.strip())}
    except (OSError, subprocess.SubprocessError):
        return {"commit": None, "tracked_tree_dirty": None}


def _character_path(repo_root: Path, slug: str) -> Path:
    return Path(repo_root) / CHARACTER_DIR / f"{slug}.json"


def _packet(pair: tuple, repo_root: Path, requirements_file: str = COMMITTED_CONFIG.requirements_file):
    return build_packet(_character_path(repo_root, pair[0]), _character_path(repo_root, pair[1]),
                        Path(repo_root) / requirements_file, Path(repo_root) / SCHEMA_PATH, repo_root=repo_root)


def _cards(pair: tuple, repo_root: Path):
    out = []
    for slug in pair:
        path = _character_path(repo_root, slug)
        out.append(parse_character(read_json(path), path.name))
    return out[0], out[1]


def _prepare(cfg: M2Config, pair: tuple, repo_root: Path):
    packet = _packet(pair, repo_root, cfg.requirements_file)
    bundle = build_request(packet, cfg)
    matches = None if cfg.expected_packet_sha256 is None else (bundle.packet_sha256_recomputed == cfg.expected_packet_sha256)
    return packet, bundle, matches


def _file_ref(name: str, sha: str, size: int) -> dict:
    return {"name": name, "sha256": sha, "size": size}


# --- dry run (A5) -------------------------------------------------------------

def dry_run(cfg: M2Config = COMMITTED_CONFIG, *, api_key: str, connection_factory: Callable = default_connection_factory,
            repo_root=REPO_ROOT, pair: Optional[tuple] = None, git_info_fn: Callable = git_info, now: Callable = utc_now) -> dict:
    """Build the exact request, count its input tokens, report the cost bound. NEVER sends a generation request."""
    _assert_unlocked(cfg)
    _assert_contract_known(cfg)
    if not api_key:
        raise HarnessStop("no API key available in the environment")
    _assert_isolated(cfg)
    pair = tuple(pair or cfg.pair)
    root = verify_root(cfg.evidence_root, repo_root)
    store = _store(cfg, root, api_key)
    store.assert_no_foreign_artifacts()
    packet, bundle, matches = _prepare(cfg, pair, Path(repo_root))
    report = {
        "record_type": f"{cfg.record_type_prefix}-dry-run/1", "status": "STOPPED", "generation_request_sent": False,
        "harness_version": HARNESS_VERSION, "git": git_info_fn(repo_root), "created_utc": now(),
        "pair": list(pair), "packet_sha256": bundle.packet_sha256_recomputed, "packet_sha256_matches_expected": matches,
        "request_body_sha256": bundle.generation_sha256, "system_prompt_sha256": bundle.system_prompt_sha256,
        "request_parameters": bundle.parameters, "milestone_blocked_by_existing_artifacts": store.attempt_artifacts(),
        **_identity(cfg),
    }
    if cfg.expected_request_body_sha256 is not None:
        report["request_body_sha256_matches_expected"] = (bundle.generation_sha256 == cfg.expected_request_body_sha256)
    name = f"{cfg.file_prefix}DRYRUN_{_stamp(now)}.json"
    try:
        count = count_input_tokens(cfg, bundle.count_bytes, api_key, connection_factory=connection_factory, now=now)
    except CountTokensStop as exc:
        report["stop_reason"] = str(exc)
        store.write_json_once(name, report)
        raise
    cost = cost_report(count["input_tokens"], cfg.max_tokens, cfg.rates, cfg.spend_cap_usd)
    report.update(status="COMPLETE", token_count={"input_tokens": count["input_tokens"], "provider_request_id": count["provider_request_id"],
                                                    "response_sha256": sha256_hex(count["raw_response"])},
                  cost_report=cost, prepaid_backstop_usd=str(cfg.prepaid_backstop_usd),
                  note="The $5 prepaid balance is an independent backstop, not a substitute for this pre-send guard.")
    headroom = _input_headroom(cfg, count["input_tokens"])
    if headroom is not None:
        report["input_headroom"] = headroom
    digest, _ = store.write_json_once(name, report)
    return dict(report, report_file=name, report_sha256=digest)


# --- the single guarded attempt (A2, A3, A6) ----------------------------------

def run(cfg: M2Config = COMMITTED_CONFIG, *, api_key: str, authorization_ref: str,
        connection_factory: Callable = default_connection_factory, repo_root=REPO_ROOT, pair: Optional[tuple] = None,
        git_info_fn: Callable = git_info, now: Callable = utc_now, sleep: Callable = time.sleep) -> dict:
    _assert_generation_unlocked(cfg)                                 # AUTH-022: before everything else, the execution lock included
    _assert_unlocked(cfg)
    _assert_contract_known(cfg)
    if not api_key:
        raise HarnessStop("no API key available in the environment")
    _assert_isolated(cfg)
    root = verify_root(cfg.evidence_root, repo_root)
    store = _store(cfg, root, api_key)
    store.assert_milestone_open()                                   # any existing attempt artifact blocks every pair
    pair = tuple(pair or cfg.pair)
    if pair != tuple(cfg.pair):
        raise HarnessStop(f"pair {pair} is not the pair this configuration approves {tuple(cfg.pair)}")
    if not (authorization_ref or "").strip():
        raise HarnessStop("an operator authorization reference is required to run")

    packet, bundle, matches = _prepare(cfg, pair, Path(repo_root))
    if matches is False:
        raise HarnessStop("the packet does not hash to the pre-declared packet_sha256; refusing to run")
    if cfg.expected_request_body_sha256 is not None and bundle.generation_sha256 != cfg.expected_request_body_sha256:
        raise HarnessStop("the generation request body does not hash to the pre-declared request_body_sha256; refusing to run")
    git = git_info_fn(repo_root)

    count = count_input_tokens(cfg, bundle.count_bytes, api_key, connection_factory=connection_factory, now=now)
    report = cost_report(count["input_tokens"], cfg.max_tokens, cfg.rates, cfg.spend_cap_usd)
    enforce_spend_guard(report)                                      # raises SpendGuardError; nothing reserved yet
    headroom = _input_headroom(cfg, count["input_tokens"])           # AUTH-022, on this run's own recount; nothing reserved yet
    if headroom is not None and not headroom["passed"]:
        raise HarnessStop(f"input-token headroom check failed: {headroom['factor']} x counted input "
                          f"({headroom['counted_input_tokens']}) plus the output ceiling bounds at {headroom['bound_usd']} USD, "
                          f"above the {headroom['cap_usd']} USD cap")

    budget = _budget(cfg, headroom, repo_root)                       # AUTH-026; nothing reserved yet
    if budget is not None and not budget["passed"]:
        raise HarnessStop(f"budget stop: {budget['spent_usd']} USD already charged plus this try's maximum of "
                          f"{budget['next_maximum_usd']} USD is above the {budget['total_usd']} USD total")

    # ---- point of no return: from here the milestone stays blocked whatever happens ----
    reserved_utc = now()
    p = cfg.file_prefix
    run_record_name, billing_name = f"{p}RUN_RECORD.json", f"{p}BILLING_ADDENDUM.json"
    reservation_id, reservation_sha = store.reserve({
        "record_type": f"{cfg.record_type_prefix}-reservation/1", "milestone": cfg.milestone_label, "state": "RESERVED",
        "pair": list(pair), "reserved_utc": reserved_utc, "authorization_ref": authorization_ref.strip(),
        "harness_version": HARNESS_VERSION, "repo_commit_sha": git["commit"], "model_id": cfg.model, "max_tokens": cfg.max_tokens,
        "packet_sha256": bundle.packet_sha256_recomputed, "request_body_sha256": bundle.generation_sha256,
        "spend_guard": report, "retry_policy": RETRY_POLICY_DECLARATION, "max_retries": cfg.max_retries,
        **({"contract": cfg.contract} if cfg.record_milestone_identity else {}),
        **({"input_headroom": headroom} if headroom is not None else {}),
        **({"budget": budget} if budget is not None else {}),
        **({"requirements_file": cfg.requirements_file} if cfg.budget_group is not None else {}),
    })
    packet_name, request_name, token_name = f"{p}PACKET.json", f"{p}REQUEST_BODY.json", f"{p}TOKEN_COUNT_RESPONSE.json"
    hashes = {store.reservation_name: reservation_sha}
    hashes[packet_name] = store.write_once(packet_name, packet.canonical_bytes)
    hashes[request_name] = store.write_once(request_name, bundle.generation_bytes)
    hashes[token_name] = store.write_once(token_name, count["raw_response"])

    def log_start(n: int) -> None:
        name = f"{p}ATTEMPT_{n}_START.json"
        hashes[name], _ = store.write_json_once(name, {"attempt": n, "reservation_id": reservation_id, "logged_utc": now(),
                                                      "step": "about to open the connection; no request byte sent"})

    def log_intent(n: int, info: dict) -> None:
        name = f"{p}ATTEMPT_{n}_SEND_INTENT.json"
        hashes[name], _ = store.write_json_once(name, {"attempt": n, "reservation_id": reservation_id, "logged_utc": now(),
                                                      "step": "connected; the request is about to be transmitted",
                                                      "path": info["path"], "recorded_request_headers": info["recorded_request_headers"]})

    def log_outcome(n: int, result) -> None:
        name = f"{p}ATTEMPT_{n}_OUTCOME.json"
        hashes[name], _ = store.write_json_once(name, {
            "attempt": n, "reservation_id": reservation_id, "logged_utc": now(), "outcome": result.outcome,
            "transmission_started": result.transmission_started, "http_status": result.http_status,
            "error_class": result.error_class, "error_detail": result.error_detail,
            "response_bytes": len(result.raw_bytes), "response_sha256": sha256_hex(result.raw_bytes)})

    outcome = send_generation(cfg, bundle.generation_bytes, api_key, connection_factory=connection_factory,
                              log_attempt_start=log_start, log_send_intent=log_intent, log_attempt_outcome=log_outcome,
                              sleep=sleep, now=now)
    final = outcome.final
    raw_sha = None
    if final.transmission_started:
        raw_sha = hashes[f"{p}RESPONSE.raw"] = store.write_once(f"{p}RESPONSE.raw", final.raw_bytes)

    message = final.message or {}
    usage = message.get("usage") or {}
    estimate = None
    if isinstance(usage.get("input_tokens"), int) and isinstance(usage.get("output_tokens"), int) \
            and cfg.rates.input_per_mtok is not None and cfg.rates.output_per_mtok is not None:
        estimate = str((Decimal(usage["input_tokens"]) * cfg.rates.input_per_mtok
                        + Decimal(usage["output_tokens"]) * cfg.rates.output_per_mtok) / Decimal(1_000_000))
    record = {
        "record_type": f"{cfg.record_type_prefix}-run-record/1", "status": outcome.status,
        "repo_commit_sha": git["commit"], "tracked_tree_dirty": git["tracked_tree_dirty"], "harness_version": HARNESS_VERSION,
        "request_sent_utc": final.request_sent_utc, "response_complete_utc": final.response_complete_utc,
        "pair": list(pair), "packet_sha256": bundle.packet_sha256_recomputed,
        "packet_sha256_matches_expected": matches, "packet_bytes_file": _file_ref(packet_name, hashes[packet_name], len(packet.canonical_bytes)),
        "model_id": cfg.model,
        "request_parameters": dict(bundle.parameters, system_prompt_sha256=bundle.system_prompt_sha256),
        "request_headers_recorded": final.recorded_request_headers,
        "request_body_sha256": bundle.generation_sha256,
        "request_body_file": _file_ref(request_name, hashes[request_name], len(bundle.generation_bytes)),
        "raw_response_sha256": raw_sha, "raw_response_size": len(final.raw_bytes) if raw_sha else None,
        "http_status": final.http_status, "provider_request_id": final.provider_request_id,
        "stop_reason": message.get("stop_reason"), "usage_input_tokens": usage.get("input_tokens"),
        "usage_output_tokens": usage.get("output_tokens"), "usage": usage or None,
        "error": {"class": final.error_class, "detail": final.error_detail} if final.error_class else None,
        "token_count": {"input_tokens": count["input_tokens"], "provider_request_id": count["provider_request_id"],
                        "response_sha256": hashes[token_name]},
        "estimated_cost": {"label": "ESTIMATE from reported usage x recorded rates; never merged with billed cost",
                           "post_response_estimate_usd": estimate, "pre_send_upper_bound": report},
        "billed_cost_addendum": {"status": "PENDING", "file": billing_name},
        "attempt_history": outcome.attempts, "retry_policy": RETRY_POLICY_DECLARATION,
        "reservation": {"id": reservation_id, "sha256": reservation_sha, "file": store.reservation_name},
        "evidence_file_hashes": dict(hashes),
        **_identity(cfg),
    }
    record_sha, _ = store.write_json_once(run_record_name, record)  # BEFORE the output text is parsed
    store.write_json_once(billing_name, {
        "record_type": f"{cfg.record_type_prefix}-billing-addendum/1", "status": "PENDING", "billed_cost_usd": None,
        "references": {"file": run_record_name, "sha256": record_sha},
        "note": "Fill from the provider's billing record in a separate, later addendum; never merge with the estimate."})

    repro = assess_reproducibility(record, outcome.status)
    verdict = {
        "record_type": f"{cfg.record_type_prefix}-verdict/1", "run_record": {"file": run_record_name, "sha256": record_sha},
        "note": "Three verdicts are recorded separately and are never combined into one score.",
        "valid": {"verdict": "NOT_EVALUATED", "reason": f"no complete output (status {outcome.status})"},
        "defensible": {"status": "PENDING_OPERATOR_REVIEW"}, "creative": {"status": "PENDING_OPERATOR_REVIEW"},
        "reproducibility": repro,
        **_identity(cfg),
    }
    if outcome.status == COMPLETE:
        card_a, card_b = _cards(pair, Path(repo_root))
        text = message_text(final.message)
        hashes[f"{p}OUTPUT_TEXT.txt"] = store.write_once(f"{p}OUTPUT_TEXT.txt", text.encode("utf-8"))
        result = validate_output(text, card_a, card_b, message.get("stop_reason"), contract=cfg.contract)
        verdict["valid"] = {"verdict": result["verdict"], "outcome_type": result["outcome_type"],
                            "failed_checks": result["failed_checks"], "checks": result["checks"]}
        if result["verdict"] == VALID:
            parsed = result["parsed"]
            if result["outcome_type"] == "proposal":
                # card first: the pair file alone, with the causal explanation and declarations kept apart
                store.write_json_once(f"{p}REVIEW_CARD.json", parsed["pair_file"])
                store.write_json_once(f"{p}REVIEW_DECLARATIONS.json", {k: v for k, v in parsed.items() if k != "pair_file"})
            else:
                store.write_json_once(f"{p}REVIEW_NO_FUSION_REPORT.json", parsed)
    verdict_sha, _ = store.write_json_once(f"{p}VERDICT.json", verdict)
    return {"status": outcome.status, "valid": verdict["valid"]["verdict"], "reproducibility": repro["verdict"],
            "reservation_id": reservation_id, "run_record_sha256": record_sha, "verdict_sha256": verdict_sha,
            "evidence_root": str(root)}


# --- CLI ----------------------------------------------------------------------

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m proposer.m2_harness",
                                     description="IMP-001 M2 harness. Each command needs its own separate operator authorization.")
    # The only selection the CLI offers: which COMMITTED configuration to use. It cannot set any value inside one.
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--milestone", choices=sorted(COMMITTED_CONFIGS), default="m2",
                        help="which committed configuration to use (default m2); m3's run is generation-locked")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("dry-run", parents=[common], help="count input tokens and report the cost bound; sends no generation request")
    runner = sub.add_parser("run", parents=[common], help="the single paid attempt")
    runner.add_argument("--authorization-ref", required=True, help="reference to the operator act authorizing this run")
    args = parser.parse_args(argv)
    cfg = COMMITTED_CONFIGS[args.milestone]

    api_key = os.environ.get(API_KEY_ENV_VAR, "")
    try:
        if args.command == "dry-run":
            out = dry_run(cfg, api_key=api_key)
        else:
            out = run(cfg, api_key=api_key, authorization_ref=args.authorization_ref)
    except (HarnessStop, SpendGuardError, CountTokensStop, EvidenceError) as exc:
        print(f"STOPPED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
