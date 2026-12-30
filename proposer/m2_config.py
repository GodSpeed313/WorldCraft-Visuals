"""
IMP-001 harness configuration (Milestone 2, and the committed Milestone 3 configuration). Standard library only.

This file is the ONLY place the experimental configurations and the evidence/
reservation roots are defined. A root is never taken from a command-line flag,
an environment variable, or any per-invocation argument; changing it needs a
reviewed code change and PR (AUTH IMP-001 M2 Harness Construction, A3; AUTH-021).

Nothing here authorizes a live call. The harness refuses to transmit a
generation request unless a separate operator authorization is supplied at run
time and every guard in m2_harness passes.
"""

from __future__ import annotations

import ntpath
from dataclasses import dataclass
from decimal import Decimal
from pathlib import PureWindowsPath
from types import MappingProxyType
from typing import Optional

HARNESS_VERSION = "imp-001-m2-harness/1.0.0"

# Pre-declared M1 packet hash for Ilse Marrow x Sable Quillon (AUTH, section 2).
EXPECTED_PACKET_SHA256 = "de29933eff89bf0803473c305cca9d549e11728f96e4209fb6a72e3a4822b060"

PROVIDER_KEY_PREFIX = "sk-ant-"
API_KEY_ENV_VAR = "ANTHROPIC_API_KEY"

# Declared stricter narrowing of Protocol Revision 2.1 section 6 (AUTH, A2).
RETRY_POLICY_DECLARATION = (
    "A retry is permitted ONLY when the harness established, from its own controlled "
    "connect step, that no byte of the generation request was transmitted. At most two "
    "retries after the initial attempt, inside one uninterrupted invocation. Any failure "
    "once transmission began, any uncertain transmission state, and any explicit HTTP "
    "error response is classified AMBIGUOUS or stopped and is never retried. A new "
    "invocation never resumes or retries an existing reservation. This is stricter than "
    "Protocol Revision 2.1 section 6, which allowed a retry after an HTTP error response."
)


@dataclass(frozen=True)
class Rates:
    """Per-million-token rates. `verified` gates generation; unverified rates fail closed."""

    input_per_mtok: Optional[Decimal]
    output_per_mtok: Optional[Decimal]
    source: str
    verified_on: Optional[str]
    verified: bool


@dataclass(frozen=True)
class M2Config:
    evidence_root: str
    model: str
    max_tokens: int
    pair: tuple
    spend_cap_usd: Decimal
    prepaid_backstop_usd: Decimal
    rates: Rates
    # Pre-declared packet hash for the approved pair; a mismatch stops the run. None skips the check.
    expected_packet_sha256: Optional[str] = None
    thinking_type: str = "adaptive"
    api_host: str = "api.anthropic.com"
    api_version: str = "2023-06-01"
    messages_path: str = "/v1/messages"
    count_tokens_path: str = "/v1/messages/count_tokens"
    max_retries: int = 2
    retry_delay_seconds: float = 5.0
    # http.client timeouts are per socket operation, not whole-request. Streaming keeps
    # the read side alive with pings, so a read timeout means the provider went silent.
    connect_timeout_seconds: float = 30.0
    read_timeout_seconds: float = 300.0
    # Header names recorded in evidence. Everything else (notably x-api-key) is never persisted.
    recorded_request_headers: tuple = ("anthropic-version", "content-type", "accept")
    # Milestone identity (AUTH-021 R1). The defaults reproduce IMP-001 M2 exactly.
    milestone_label: str = "IMP-001 M2"
    file_prefix: str = "M2_"
    record_type_prefix: str = "imp-001-m2"
    contract: str = "imp-001-m2"
    # Whether records add "milestone" and "contract" keys. False keeps every M2 record key-for-key unchanged.
    record_milestone_identity: bool = False
    # When True, dry_run and run stop before doing anything else (AUTH-021 R4). Only a reviewed code change clears it.
    execution_locked: bool = False
    # When True, run (never dry_run) stops as its first action (AUTH-022). Only a reviewed code change clears it.
    generation_locked: bool = False
    # Pre-declared SHA-256 of the generation request body. None skips the check (M2).
    expected_request_body_sha256: Optional[str] = None
    # When set, run also requires factor x counted input x input rate + max_tokens x output rate <= spend cap. None skips it (M2).
    input_token_headroom_factor: Optional[Decimal] = None
    # Which permitted REQ-001 file the packet embeds (AUTH-026). The default is v1.0, as M2 and M3 used.
    requirements_file: str = "proposer/inputs/req_001_v1.0_sections_1-5.md"
    # Runs that share one total budget (AUTH-026). `sequence` fixes their order. None/0 means no shared budget (M2, M3).
    budget_group: Optional[str] = None
    budget_total_usd: Optional[Decimal] = None
    sequence: int = 0


# Standard Claude Opus 5.5 rates, verified on 2026-11-15 against the provider's pricing
# page (https://platform.claude.com/docs/en/about-claude/pricing): $4 / MTok base input,
# $20 / MTok output. They apply to this request, which uses no Batch API, fast mode,
# prompt caching or non-default data residency. Verified pricing only lets the spending
# guard compute its bound; it does not by itself permit generation. The reservation,
# authorization reference, evidence-root and every other guard still apply. Changing a
# rate or the verified flag needs a reviewed code change and PR.
COMMITTED_RATES = Rates(
    input_per_mtok=Decimal("4.00"),
    output_per_mtok=Decimal("20.00"),
    source="https://platform.claude.com/docs/en/about-claude/pricing",
    verified_on="2026-11-15",
    verified=True,
)

COMMITTED_CONFIG = M2Config(
    evidence_root=r"C:\Users\User\WorldCraft-Evidence\imp-001-m2",
    model="claude-opus-5-5",
    max_tokens=64000,
    pair=("ilse_marrow", "sable_quillon"),
    spend_cap_usd=Decimal("2.00"),
    prepaid_backstop_usd=Decimal("5"),
    rates=COMMITTED_RATES,
    expected_packet_sha256=EXPECTED_PACKET_SHA256,
)

# IMP-001 M3 (AUTH-021, AUTH-022). Pell Dunmore x Tamsin Vey; packet hash computed offline from the unmodified
# proposer/packet.py. AUTH-021 carried the model, token ceiling, spend cap and backstop over from M2 as
# placeholders; M3.2 confirmed those values under AUTH-022. M3 has its own rates object, re-verified on
# 2026-12-06, and COMMITTED_RATES (M2) is unchanged. The execution lock is clear so the free dry run can run;
# the generation lock is set, so this configuration cannot make a generation call until a reviewed
# change under AUTH-022 Gate C clears it.
EXPECTED_M3_PACKET_SHA256 = "d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d"
EXPECTED_M3_REQUEST_BODY_SHA256 = "0dc07145c4cbd2cac85c675a4c10d0227d91e5ff1a6d05be851e9fa11c68e22f"

M3_RATES = Rates(
    input_per_mtok=Decimal("4.00"),
    output_per_mtok=Decimal("20.00"),
    source="https://platform.claude.com/docs/en/about-claude/pricing",
    verified_on="2026-12-06",
    verified=True,
)

COMMITTED_M3_CONFIG = M2Config(
    evidence_root=r"C:\Users\User\WorldCraft-Evidence\imp-001-m3",
    model=COMMITTED_CONFIG.model,
    max_tokens=COMMITTED_CONFIG.max_tokens,
    pair=("pell_dunmore", "tamsin_vey"),
    spend_cap_usd=COMMITTED_CONFIG.spend_cap_usd,
    prepaid_backstop_usd=COMMITTED_CONFIG.prepaid_backstop_usd,
    rates=M3_RATES,
    expected_packet_sha256=EXPECTED_M3_PACKET_SHA256,
    milestone_label="IMP-001 M3",
    file_prefix="M3_",
    record_type_prefix="imp-001-m3",
    contract="imp-001-text-v2",
    record_milestone_identity=True,
    execution_locked=True,  # AUTH-022 closure (C.6): both M3 locks restored after the single Gate C run
    generation_locked=True,  # AUTH-022 closure (C.6): both M3 locks restored after the single Gate C run
    expected_request_body_sha256=EXPECTED_M3_REQUEST_BODY_SHA256,
    input_token_headroom_factor=Decimal("1.25"),
)

# IMP-001 M4 (AUTH-026). Pell Dunmore x Tamsin Vey, five independent tries in a fixed, interleaved order: three with
# REQ-001 v1.2 and two with v1.1 plus the same pair-file guide. Every other setting is identical. All five share one
# total budget. All five were used on 2026-12-26 under the AUTH-026 Stage 2 approval, and both locks are restored.
# The rates are M3's and must be re-verified on the day of the runs.
M4_BUDGET_GROUP = "imp-001-m4"
M4_BUDGET_TOTAL_USD = Decimal("5.00")
M4_BASELINE_REQUIREMENTS = "proposer/inputs/req_001_v1.1-format_sections_1-5.md"
M4_CREATIVE_REQUIREMENTS = "proposer/inputs/req_001_v1.2_sections_1-5.md"
# requirements file -> (packet SHA-256, generation request body SHA-256), computed offline.
M4_EXPECTED_HASHES = MappingProxyType({
    M4_BASELINE_REQUIREMENTS: ("f12ce226310a1e2c5cb77a09ad8e5ba141114e7efc96f407f6be7e7c9ec676db",
                               "12ad7be3411429c184f3efd7adb3d0c563de330e8b615226de6e38438a52ca88"),
    M4_CREATIVE_REQUIREMENTS: ("cbbb8de87afa32b497f511e6b927334d10175d4cc8e388e35d7e3abf0ba9b221",
                               "596457fabd6b393a3244b7fccdb742859b3fc969b18a29b1127f28a300333288"),
})
M4_ORDER = (M4_CREATIVE_REQUIREMENTS, M4_BASELINE_REQUIREMENTS, M4_CREATIVE_REQUIREMENTS,
            M4_BASELINE_REQUIREMENTS, M4_CREATIVE_REQUIREMENTS)


def _m4_config(sequence: int, requirements_file: str) -> M2Config:
    packet_sha, body_sha = M4_EXPECTED_HASHES[requirements_file]
    return M2Config(
        evidence_root=rf"C:\Users\User\WorldCraft-Evidence\imp-001-m4\try-{sequence}",
        model=COMMITTED_CONFIG.model,
        max_tokens=COMMITTED_CONFIG.max_tokens,
        pair=("pell_dunmore", "tamsin_vey"),
        spend_cap_usd=Decimal("1.50"),
        prepaid_backstop_usd=COMMITTED_CONFIG.prepaid_backstop_usd,
        rates=M3_RATES,
        expected_packet_sha256=packet_sha,
        milestone_label=f"IMP-001 M4 try {sequence}",
        file_prefix=f"M4{sequence}_",
        record_type_prefix="imp-001-m4",
        contract="imp-001-text-v3",
        record_milestone_identity=True,
        execution_locked=True,  # AUTH-026 closure: both locks restored after the five Stage 3 tries
        generation_locked=True,  # AUTH-026 closure: both locks restored after the five Stage 3 tries
        expected_request_body_sha256=body_sha,
        input_token_headroom_factor=Decimal("1.25"),
        requirements_file=requirements_file,
        budget_group=M4_BUDGET_GROUP,
        budget_total_usd=M4_BUDGET_TOTAL_USD,
        sequence=sequence,
    )


COMMITTED_M4_CONFIGS = MappingProxyType({f"m4-{n}": _m4_config(n, req) for n, req in enumerate(M4_ORDER, start=1)})

# The only configurations the CLI can select (AUTH-021 R7). Read-only.
COMMITTED_CONFIGS = MappingProxyType({"m2": COMMITTED_CONFIG, "m3": COMMITTED_M3_CONFIG, **COMMITTED_M4_CONFIGS})


def _windows_parts(path: str) -> list:
    return [part.casefold() for part in PureWindowsPath(path).parts]


def _is_prefix_either_way(pa: list, pb: list) -> bool:
    n = min(len(pa), len(pb))
    return pa[:n] == pb[:n]


def roots_overlap(a: str, b: str) -> bool:
    """True when two evidence roots are equal, or one contains the other.

    Committed roots are Windows paths, which platform path functions treat as relative on the Linux CI
    runner, so both sides are compared as Windows paths, case-insensitively, on every platform.

    PureWindowsPath does not resolve ".." components, and a root such as `<m3 root>\\..\\imp-001-m2` is
    the M2 root once resolved. Each side is therefore compared both as written and with ".." lexically
    resolved (ntpath.normpath, which is also platform-independent); a pair overlaps if ANY combination
    does, so the check can only refuse more, never less, than the as-written comparison. The harness's
    root verification later requires the resolved path to be the real one, so lexical resolution is the
    same reading that verification applies.
    """
    forms_a = (_windows_parts(a), _windows_parts(ntpath.normpath(a)))
    forms_b = (_windows_parts(b), _windows_parts(ntpath.normpath(b)))
    return any(_is_prefix_either_way(fa, fb) for fa in forms_a for fb in forms_b)


__all__ = [
    "API_KEY_ENV_VAR",
    "COMMITTED_CONFIG",
    "COMMITTED_CONFIGS",
    "COMMITTED_M3_CONFIG",
    "COMMITTED_M4_CONFIGS",
    "COMMITTED_RATES",
    "EXPECTED_M3_PACKET_SHA256",
    "EXPECTED_M3_REQUEST_BODY_SHA256",
    "EXPECTED_PACKET_SHA256",
    "HARNESS_VERSION",
    "M2Config",
    "M3_RATES",
    "M4_BASELINE_REQUIREMENTS",
    "M4_BUDGET_TOTAL_USD",
    "M4_CREATIVE_REQUIREMENTS",
    "M4_EXPECTED_HASHES",
    "M4_ORDER",
    "PROVIDER_KEY_PREFIX",
    "RETRY_POLICY_DECLARATION",
    "Rates",
    "roots_overlap",
]
