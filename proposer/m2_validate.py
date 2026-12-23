"""
IMP-001 M2 mechanical validity (the VALID verdict only). Standard library only.

Implements the REQ-001 section 5 checks named in Protocol Revision 2.1 section 3, reusing
`fusion_synthesis.schema.parse_pair` / `validate_pair` for the pair file. This module never
repairs, rewrites, regenerates or retries output: an output that fails any check is INVALID,
with the failed checks listed.

It makes no judgment about whether a fusion is DEFENSIBLE or CREATIVE. Those verdicts belong
to the operator and are recorded separately by the harness.

Output contracts (AUTH-020). `validate_output` takes a keyword-only `contract`. The default,
"imp-001-m2", is the historical contract and is unchanged. "imp-001-text-v2" is a successor TEXT
contract that reads no-fusion candidate fields when their labels start lines, and that widens only
the separator syntax of DECLARED LEVELS. A VALID result under either contract is mechanical validity
and says nothing about defensibility, creativity or correctness.

"imp-001-text-v3" (AUTH-025) is "imp-001-text-v2" plus one thing: a single code fence around the whole output is
set aside, and recorded in an `outer_fence` check. It also names the line found when the header check fails.
No content check is relaxed.
"""

from __future__ import annotations

import json
import re
from typing import Optional

from fusion_synthesis.schema import SchemaError, parse_pair, validate_pair

VALID = "VALID"
INVALID = "INVALID"
CONTRACT_LEGACY = "imp-001-m2"
CONTRACT_V2 = "imp-001-text-v2"
CONTRACT_V3 = "imp-001-text-v3"
CONTRACTS = (CONTRACT_LEGACY, CONTRACT_V2, CONTRACT_V3)
_V2_GRAMMARS = (CONTRACT_V2, CONTRACT_V3)    # v3 reads candidate fields and levels exactly as v2 does
PROVENANCES = ("defensibly derived", "invented bridge")

PROPOSAL_MARKERS = ("PAIR FILE", "CAUSAL EXPLANATION", "DECLARED LEVELS", "DECLARED PROVENANCE",
                    "LIMITATION SOURCES", "DISCLOSED UNCERTAINTIES")
CAUSAL_LABELS = (("parent_1", r"Parent 1 contribution \(property ids\)"),
                 ("parent_2", r"Parent 2 contribution \(property ids\)"),
                 ("interaction", r"Interaction(?=\s*:)"),
                 ("beyond_either_parent", r"Beyond either parent\?"))

_CANDIDATE_RE = re.compile(r"^\s*CANDIDATE\s+(\d+)\s*:\s*(.*)$", re.IGNORECASE)
_CANDIDATE_BODY_RE = re.compile(
    r"^(?P<mech>.*?);\s*failed\s+tests?(?:\(s\))?\s*:\s*(?P<failed>.*?);\s*property\s+ids\s*:\s*(?P<ids>.*)$",
    re.IGNORECASE | re.DOTALL)
_LEVELS_RE = re.compile(r"shared\s+structure\s*(\d+)\s*;\s*emergence\s*(\d+)", re.IGNORECASE)
_BULLETS = re.escape("-*" + chr(0x2022))      # hyphen, asterisk, bullet; built at run time to keep this file ASCII
_LIMITATION_RE = re.compile(rf"^\s*(?:[{_BULLETS}]\s*)?(?P<lim>.+?)\s*->\s*(?P<src>.+?)\s*$")

# --- successor contract "imp-001-text-v2" -------------------------------------------------
# Line breaks are never collapsed here: the patterns below use [ \t] where the legacy ones use \s,
# so a line break can only ever be a line break. Only the successor code paths use these objects.
_V2_FAILED_LABEL = r"failed[ \t]+tests?(?:\(s\))?[ \t]*:"
_V2_IDS_LABEL = r"property[ \t]+ids[ \t]*:"
_V2_LABEL_RE = re.compile(rf"(?P<failed>{_V2_FAILED_LABEL})|(?P<ids>{_V2_IDS_LABEL})", re.IGNORECASE)
_V2_LINE_START_RE = re.compile(rf"[ \t]*(?:[{_BULLETS}][ \t]*)?\Z")     # a line start, with an optional bullet
_V2_MECHANISM_LABEL_RE = re.compile(r"\A\s*mechanism[ \t]*:", re.IGNORECASE)
_V2_TRAILING_SEPARATOR_RE = re.compile(r"[\s;]+\Z")
_V2_STRUCTURAL_RE = re.compile(rf"[\s;{_BULLETS}]")                     # tokens that never count as content
_V2_LEVELS_RE = re.compile(r"shared[ \t]+structure[ \t]+([0-9]+)[ \t]*(?:;|,|\n)[ \t]*emergence[ \t]+([0-9]+)",
                           re.IGNORECASE)
_V2_LABEL_NAMES = {"failed": "failed test(s)", "ids": "property ids"}

# --- contract "imp-001-text-v3" -----------------------------------------------------------
# A "fence-like line" is any line that holds FENCE anywhere in it.
FENCE = "`" * 3
_FENCE_OPEN_RE = re.compile(rf"{FENCE}[A-Za-z]*[ \t]*")
_FENCE_CLOSE_RE = re.compile(rf"{FENCE}[ \t]*")


def _norm(text: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


class _Checks:
    def __init__(self):
        self.items: list = []

    def add(self, name: str, passed: bool, detail: str = "") -> bool:
        self.items.append({"name": name, "passed": bool(passed), "detail": detail})
        return bool(passed)

    @property
    def failed(self) -> list:
        return [c["name"] for c in self.items if not c["passed"]]


def _marker_lines(lines: list, name: str) -> list:
    pattern = re.compile(rf"^\s*{re.escape(name)}\s*:(.*)$", re.IGNORECASE)
    return [(i, m.group(1)) for i, line in enumerate(lines) if (m := pattern.match(line))]


def _sections(lines: list, names: tuple) -> Optional[dict]:
    """Each marker must occur exactly once and in the given order; returns {name: section text}."""
    found = {}
    for name in names:
        hits = _marker_lines(lines, name)
        if len(hits) != 1:
            return None
        found[name] = hits[0]
    order = [found[n][0] for n in names]
    if order != sorted(order):
        return None
    starts = order + [len(lines)]
    out = {}
    for pos, name in enumerate(names):
        body = [found[name][1]] + lines[starts[pos] + 1:starts[pos + 1]]
        out[name] = "\n".join(l for l in body if not l.strip().startswith("---")).strip()
    return out


def _labelled(text: str, labels: tuple) -> dict:
    """Split a block into labelled sub-fields; a label's value runs to the next label."""
    marks = []
    for key, pattern in labels:
        m = re.search(rf"^\s*{pattern}\s*:?(.*)$", text, re.IGNORECASE | re.MULTILINE)
        if m:
            marks.append((m.start(), m.start(1), key))
    marks.sort()
    out = {}
    for n, (start, value_start, key) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(text)
        out[key] = text[value_start:end].strip()
    return out


def _json_from_block(block: str):
    body = block.strip()
    fence = re.match(r"^```[A-Za-z]*\s*\n(.*?)\n?```$", body, re.DOTALL)
    if fence:
        body = fence.group(1).strip()
    value, end = json.JSONDecoder().raw_decode(body)
    if body[end:].strip():
        raise ValueError("text follows the JSON pair file")
    return value


def _label_cut(body: str, start: int) -> Optional[int]:
    """Where the structural separator in front of the label at `start` begins, or None if the label is misplaced.

    A label is legal only at a line start (optionally after one bullet) or right after a `;`, ignoring
    spaces and tabs. For a line-start label the separator begins at the start of its line, so indentation
    and the bullet are part of it. A line break is never ignored: it is what makes a line start.
    """
    line_start = body.rfind("\n", 0, start) + 1
    prefix = body[line_start:start]
    if _V2_LINE_START_RE.match(prefix):
        return line_start
    if prefix.rstrip(" \t").endswith(";"):
        return start
    return None


def _candidate_fields_v2(body: str):
    """The successor candidate grammar (R3): (mechanism, failed tests, property ids), or a fault string.

    Nothing is repaired, inferred or defaulted. The first fault found is reported, in this order: a
    misplaced label, a duplicate label, a missing label, reversed order, then an empty field.
    """
    found = [(m.start(), m.end(), "failed" if m.group("failed") else "ids") for m in _V2_LABEL_RE.finditer(body)]
    cuts = {}
    for start, _end, kind in found:
        cut = _label_cut(body, start)
        if cut is None:
            return f"misplaced label: {_V2_LABEL_NAMES[kind]}"
        cuts[start] = cut
    for kind in ("failed", "ids"):
        if sum(1 for f in found if f[2] == kind) > 1:
            return f"duplicate label: {_V2_LABEL_NAMES[kind]}"
    for kind in ("failed", "ids"):
        if not any(f[2] == kind for f in found):
            return f"missing label: {_V2_LABEL_NAMES[kind]}"
    (f_start, f_end, f_kind), (i_start, i_end, _) = found
    if f_kind != "failed":
        return "labels in reversed order"
    # Field boundaries exclude the complete separator that belongs to the label that follows.
    mech = _V2_TRAILING_SEPARATOR_RE.sub("", body[:cuts[f_start]])
    mech = _V2_MECHANISM_LABEL_RE.sub("", mech, count=1).strip()
    failed = _V2_TRAILING_SEPARATOR_RE.sub("", body[f_end:cuts[i_start]]).strip()
    ids = body[i_end:].strip()
    for name, value in (("mechanism", mech), ("failed-tests field", failed), ("property-ids field", ids)):
        if not _V2_STRUCTURAL_RE.sub("", value):          # separator tokens never satisfy a non-empty field
            return f"empty {name}"
    return mech, failed, ids


def _levels_v2(section: str):
    """The successor DECLARED LEVELS grammar (R4): (shared structure, emergence) or None. Line breaks are kept."""
    section = section[:-1] if section.endswith(".") else section
    m = _V2_LEVELS_RE.fullmatch(section)
    return (int(m.group(1)), int(m.group(2))) if m else None


def _interior_fault(inner: list) -> Optional[str]:
    """What is wrong with the fence-like lines between the outer fence lines, or None.

    Allowed: none at all, or one matched pair that encloses the whole PAIR FILE section of a proposal.
    """
    count = sum(FENCE in line for line in inner)
    if not count:
        return None
    head = next((l for l in inner if l.strip()), "")
    if not re.match(r"^OUTCOME:\s*proposal\s*$", head.strip(), re.IGNORECASE):
        return "only a proposal may hold a fence-like line inside the outer fence"
    pair, causal = _marker_lines(inner, "PAIR FILE"), _marker_lines(inner, "CAUSAL EXPLANATION")
    if count == 2 and len(pair) == 1 and len(causal) == 1 and pair[0][0] < causal[0][0]:
        start, rest = pair[0]
        section = [rest] + inner[start + 1:causal[0][0]]
        block = "\n".join(l for l in section if not l.strip().startswith("---")).strip().split("\n")
        if len(block) > 1 and _FENCE_OPEN_RE.fullmatch(block[0].strip()) and _FENCE_CLOSE_RE.fullmatch(block[-1].strip()):
            return None
    return "the only fence-like lines allowed inside are one matched pair enclosing the PAIR FILE JSON"


def _outer_fence(lines: list) -> tuple:
    """(passed, detail, lines) for v3. A sound outer fence is blanked, not deleted, so line numbers still hold."""
    filled = [i for i, line in enumerate(lines) if line.strip()]
    if not filled or not lines[filled[0]].startswith(FENCE):
        return True, "absent: no outer code fence", lines
    first, last = filled[0], filled[-1]
    if not _FENCE_OPEN_RE.fullmatch(lines[first]):
        fault = "the opening line holds more than three backticks, letters and trailing spaces"
    elif first == last or not _FENCE_CLOSE_RE.fullmatch(lines[last]):
        fault = "the last non-empty line is not a closing fence"
    else:
        fault = _interior_fault(lines[first + 1:last])
    if fault:
        return False, f"faulty: {fault}; nothing was removed", lines
    rest = list(lines)
    rest[first] = rest[last] = ""
    return True, f"set aside: outer code fence on lines {first + 1} and {last + 1}", rest


def validate_output(text: str, card_a, card_b, stop_reason: Optional[str], *, contract: str = CONTRACT_LEGACY) -> dict:
    """Mechanical validity of one proposer output under the named contract (default: the historical one).

    An unknown `contract` raises ValueError before any check runs; nothing falls back to either contract.
    """
    if not isinstance(contract, str) or contract not in CONTRACTS:
        raise ValueError(f"unknown output contract {contract!r}; expected one of {CONTRACTS}")
    result = _validate(text, card_a, card_b, stop_reason, contract)
    if contract != CONTRACT_LEGACY:
        result["contract"] = contract
    return result


def _validate(text: str, card_a, card_b, stop_reason: Optional[str], contract: str) -> dict:
    """Mechanical validity of one proposer output. `card_a`/`card_b` are the two parsed CharacterCards."""
    checks = _Checks()
    props = {p.id: ("A" if p in card_a.properties else "B") for p in (*card_a.properties, *card_b.properties)}
    id_re = re.compile(rf"(?<![A-Za-z0-9_.])(?:{re.escape(card_a.slug)}|{re.escape(card_b.slug)})\.[A-Za-z0-9_]+")

    def ids_in(s: str) -> tuple:
        found = id_re.findall(s)
        return [i for i in found if i in props], [i for i in found if i not in props]

    checks.add("complete_output", stop_reason == "end_turn", f"stop_reason={stop_reason!r}; only 'end_turn' is a complete output")

    lines = (text or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if contract == CONTRACT_V3:
        fence_ok, fence_detail, lines = _outer_fence(lines)
        checks.add("outer_fence", fence_ok, fence_detail)
    number, first = next(((n, l) for n, l in enumerate(lines, 1) if l.strip()), (0, ""))
    head = re.match(r"^OUTCOME:\s*(proposal|no-fusion)\s*$", first.strip(), re.IGNORECASE)
    if not head:
        detail = "the first non-empty line must be 'OUTCOME: proposal' or 'OUTCOME: no-fusion'"
        if contract == CONTRACT_V3:
            detail += f"; found line {number}: {first[:80]!r}" if number else "; the output has no non-empty line"
        checks.add("template_structure", False, detail)
        return _result(checks, None, None)
    kind = head.group(1).lower()
    has_proposal = any(_marker_lines(lines, m) for m in PROPOSAL_MARKERS)
    has_nofusion = bool(_marker_lines(lines, "STATEMENT")) or any(_CANDIDATE_RE.match(l) for l in lines)
    if not checks.add("single_output_type", not (has_proposal and has_nofusion),
                      "the text contains both proposal and no-fusion sections; exactly one output is allowed"):
        return _result(checks, kind, None)

    parsed = (_proposal(lines, card_a, card_b, checks, ids_in, props, contract) if kind == "proposal"
              else _no_fusion(lines, checks, ids_in, contract))
    return _result(checks, kind, parsed)


def _result(checks: _Checks, kind: Optional[str], parsed: Optional[dict]) -> dict:
    failed = checks.failed
    return {"verdict": INVALID if failed else VALID, "outcome_type": kind, "checks": checks.items,
            "failed_checks": failed, "parsed": None if failed else parsed}


# --- proposal -----------------------------------------------------------------

def _proposal(lines, card_a, card_b, checks, ids_in, props, contract: str = CONTRACT_LEGACY) -> Optional[dict]:
    sec = _sections(lines, PROPOSAL_MARKERS)
    if not checks.add("template_structure", sec is not None,
                      "every proposal heading must appear exactly once, in template order: " + "; ".join(PROPOSAL_MARKERS)):
        return None

    parsed = {"pair_file": None, "causal_explanation": {}, "declared_levels": {}, "declared_provenance": None,
              "limitation_sources": [], "disclosed_uncertainties": sec["DISCLOSED UNCERTAINTIES"]}

    # pair file: parse, schema, cross-validation against the two character cards
    pair = None
    raw = None
    try:
        raw = _json_from_block(sec["PAIR FILE"])
        checks.add("pair_file_parses", isinstance(raw, dict), "the pair file must be one JSON object")
    except (ValueError, json.JSONDecodeError) as exc:
        checks.add("pair_file_parses", False, f"pair file is not valid JSON: {exc}")
    if isinstance(raw, dict):
        parsed["pair_file"] = raw
        try:
            pair = parse_pair(raw, "proposed pair file")
            checks.add("pair_file_schema", True)
        except SchemaError as exc:
            checks.add("pair_file_schema", False, str(exc))
    if pair is not None:
        by_name = {card_a.name: card_a, card_b.name: card_b}
        if pair.a in by_name and pair.b in by_name and pair.a != pair.b:
            try:
                validate_pair(pair, by_name[pair.a], by_name[pair.b])
                checks.add("pair_file_cross_validation", True)
            except SchemaError as exc:
                checks.add("pair_file_cross_validation", False, str(exc))
        else:
            checks.add("pair_file_cross_validation", False, f"pair file names {pair.a!r}/{pair.b!r} are not exactly the two packet characters")
        deps = set(pair.interaction.dependency_ids)
        side_a = any(props.get(d) == "A" for d in deps)
        side_b = any(props.get(d) == "B" for d in deps)
        checks.add("interaction_depends_on_both_parents", side_a and side_b,
                   "interaction.dependency_ids must include at least one property from each parent")
        covered = {o.property_id for o in pair.trait_outcomes}
        missing = sorted(set(props) - covered)
        checks.add("trait_outcomes_cover_all_properties", not missing and len(covered) == len(pair.trait_outcomes),
                   f"missing: {missing}" if missing else "each property exactly once")

    # causal explanation: valid property ids, both parents cited
    causal = _labelled(sec["CAUSAL EXPLANATION"], CAUSAL_LABELS)
    parsed["causal_explanation"] = causal
    have = all(causal.get(k) for k, _ in CAUSAL_LABELS)
    checks.add("causal_explanation_complete", have, "Parent 1, Parent 2, Interaction and Beyond-either-parent must all be filled in")
    p1, bad1 = ids_in(causal.get("parent_1", ""))
    p2, bad2 = ids_in(causal.get("parent_2", ""))
    checks.add("parent_contributions_cite_valid_ids", bool(p1) and bool(p2) and not bad1 and not bad2,
               f"unknown ids: {sorted(set(bad1 + bad2))}" if bad1 or bad2 else "each contribution must cite at least one property id")
    cited = set(p1 + p2)
    checks.add("citations_from_both_parents", any(props[i] == "A" for i in cited) and any(props[i] == "B" for i in cited),
               "the cited property ids must include at least one from each parent")

    # declared levels and provenance
    if contract in _V2_GRAMMARS:
        lv = _levels_v2(sec["DECLARED LEVELS"])
    else:
        m_lv = _LEVELS_RE.search(sec["DECLARED LEVELS"])
        lv = (int(m_lv.group(1)), int(m_lv.group(2))) if m_lv else None
    shared, emergence = lv if lv is not None else (None, None)
    parsed["declared_levels"] = {"shared_structure": shared, "emergence": emergence}
    checks.add("declared_levels_present", lv is not None and shared in (1, 2, 3) and emergence in (2, 3),
               "need 'shared structure <1-3>' then one separator (';', ',' or one line break) then 'emergence <2|3>'"
               if contract in _V2_GRAMMARS else "need 'shared structure <1-3>; emergence <2|3>'")
    prov = _norm(sec["DECLARED PROVENANCE"])
    parsed["declared_provenance"] = sec["DECLARED PROVENANCE"].strip()
    checks.add("provenance_declared", prov in PROVENANCES, "must be 'Defensibly Derived' or 'Invented Bridge'")
    checks.add("disclosed_uncertainties_present", bool(sec["DISCLOSED UNCERTAINTIES"].strip()), "write 'none' if there are none")

    # every limitation carries a source
    entries = []
    for line in sec["LIMITATION SOURCES"].split("\n"):
        m = _LIMITATION_RE.match(line)
        if m:
            entries.append({"limitation": m.group("lim"), "source": m.group("src")})
    parsed["limitation_sources"] = entries
    _, bad_src = ids_in(" ".join(e["source"] for e in entries))
    unmatched = []
    if pair is not None:
        for limitation in pair.emergent.limitations:
            n = _norm(limitation)
            if not any(_norm(e["limitation"]) == n or (len(n) >= 10 and (n in _norm(e["limitation"]) or _norm(e["limitation"]) in n))
                       for e in entries):
                unmatched.append(limitation)
    checks.add("limitations_sourced", pair is not None and not unmatched and not bad_src and bool(entries),
               (f"limitations with no 'limitation -> source' line: {unmatched}" if unmatched else "")
               + (f" unknown property ids in sources: {sorted(set(bad_src))}" if bad_src else "")
               or "every emergent-ability limitation needs a 'limitation -> source' line")
    return parsed


# --- no-fusion ----------------------------------------------------------------

def _no_fusion(lines, checks, ids_in, contract: str = CONTRACT_LEGACY) -> Optional[dict]:
    statement = _marker_lines(lines, "STATEMENT")
    ok_statement = len(statement) == 1 and _norm(statement[0][1]) == "no defensible fusion found"
    if not checks.add("template_structure", ok_statement, "need exactly one 'STATEMENT: no defensible fusion found'"):
        return None

    candidates = []
    for i, line in enumerate(lines):
        m = _CANDIDATE_RE.match(line)
        if m:
            body = m.group(2)
            j = i + 1
            while j < len(lines) and not (_CANDIDATE_RE.match(lines[j]) or _marker_lines([lines[j]], "FEWER THAN THREE BECAUSE")
                                          or lines[j].strip().startswith("---")):
                body += "\n" + lines[j]
                j += 1
            candidates.append((int(m.group(1)), body.strip()))
    numbers = [n for n, _ in candidates]
    checks.add("candidate_count_and_numbering", 1 <= len(candidates) <= 3 and numbers == list(range(1, len(candidates) + 1)),
               f"need 1-3 candidates numbered 1..n in order; got {numbers}")

    parsed_c, rejected_ok, ids_ok, details, malformed = [], True, True, [], []
    for n, body in candidates:
        if contract in _V2_GRAMMARS:
            fields = _candidate_fields_v2(body)
            if isinstance(fields, str):
                malformed.append(f"candidate {n}: {fields}")
                rejected_ok = ids_ok = False
                details.append(f"candidate {n}: labels malformed, not evaluated")
                continue
            mech, failed, ids = fields
        else:
            m = _CANDIDATE_BODY_RE.match(body)
            if not m:
                rejected_ok = ids_ok = False
                details.append(f"candidate {n}: need '<mechanism>; failed test(s): <...>; property ids: <...>'")
                continue
            mech, failed, ids = m.group("mech").strip(), m.group("failed").strip(), m.group("ids").strip()
        good, bad = ids_in(ids)
        if not mech or not failed:
            rejected_ok = False
            details.append(f"candidate {n}: mechanism and failed test(s) must both be stated")
        if not good or bad:
            ids_ok = False
            details.append(f"candidate {n}: property ids must be real and non-empty (unknown: {sorted(set(bad))})")
        parsed_c.append({"candidate": n, "mechanism": mech, "failed_tests": failed, "property_ids": good})
    if contract in _V2_GRAMMARS:
        checks.add("candidate_labels_well_formed", not malformed, "; ".join(malformed))
    checks.add("candidates_each_rejected", rejected_ok and bool(candidates), "; ".join(details))
    checks.add("candidate_property_ids_valid", ids_ok and bool(candidates), "; ".join(details))
    norms = [_norm(c["mechanism"]) for c in parsed_c]
    checks.add("candidates_distinct", len(set(norms)) == len(norms), "candidate mechanisms must not be restatements of identical text")

    fewer = _marker_lines(lines, "FEWER THAN THREE BECAUSE")
    explained = bool(fewer) and bool(fewer[0][1].strip() or any(l.strip() for l in lines[fewer[0][0] + 1:]))
    checks.add("fewer_than_three_explained", len(candidates) >= 3 or explained, "fewer than three candidates need 'FEWER THAN THREE BECAUSE: ...'")
    return {"statement": "no defensible fusion found", "candidates": parsed_c,
            "fewer_than_three_because": fewer[0][1].strip() if fewer else None}


# --- reproducibility (Q3) -----------------------------------------------------

BASE_REQUIRED = ("repo_commit_sha", "harness_version", "request_sent_utc", "pair", "packet_sha256", "packet_bytes_file",
                 "model_id", "request_parameters", "request_body_sha256", "estimated_cost", "billed_cost_addendum",
                 "attempt_history", "retry_policy", "reservation")
RESPONSE_REQUIRED = ("response_complete_utc", "raw_response_sha256", "provider_request_id", "stop_reason",
                     "usage_input_tokens", "usage_output_tokens")


def assess_reproducibility(record: dict, status: str) -> dict:
    """REPRODUCIBLE unless a required audit field is absent. A PENDING billed cost is not absence."""
    required = BASE_REQUIRED + (RESPONSE_REQUIRED if status == "COMPLETE" else ())
    if status == "NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED":      # nothing was ever sent, so there is no send time
        required = tuple(k for k in required if k != "request_sent_utc")
    missing = [k for k in required if record.get(k) in (None, "", {}, [])]
    return {"verdict": "NOT REPRODUCIBLE" if missing else "REPRODUCIBLE", "missing_fields": missing}


__all__ = ["CONTRACTS", "CONTRACT_LEGACY", "CONTRACT_V2", "CONTRACT_V3", "INVALID", "VALID", "assess_reproducibility", "validate_output"]
