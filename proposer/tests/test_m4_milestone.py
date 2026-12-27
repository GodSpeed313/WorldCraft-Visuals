"""IMP-001 M4 (AUTH-026): five locked tries, two instruction versions, one shared budget. Offline; no real network."""

from __future__ import annotations

import dataclasses
import hashlib
import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest import mock

from proposer import m2_harness
from proposer.m2_config import (COMMITTED_CONFIG, COMMITTED_CONFIGS, COMMITTED_M3_CONFIG, COMMITTED_M4_CONFIGS,
                                M4_BASELINE_REQUIREMENTS, M4_CREATIVE_REQUIREMENTS, M4_EXPECTED_HASHES, roots_overlap)
from proposer.m2_harness import HarnessStop, dry_run, run
from proposer.packet import REPO_ROOT
from proposer.tests.m2_support import FAKE_KEY, FakeFactory, count_ok, fake_git, gen_ok

GUIDE_START, GUIDE_END = "**Pair-file guide (format only)**", "## 5. How your output is judged"


def text_of(rel):
    return (REPO_ROOT / rel).read_bytes().decode("utf-8")


def guide_of(text):
    return text[text.index(GUIDE_START):text.index(GUIDE_END)]


class M4InstructionTests(unittest.TestCase):
    def test_both_versions_match_their_reviewed_hashes(self):
        for rel, size, digest in (
                (M4_BASELINE_REQUIREMENTS, 14852, "ba9ac51a870f5dff0cd110adbe34dea20e0d578baf8e7b19c0f31749edc1eb21"),
                (M4_CREATIVE_REQUIREMENTS, 16375, "36efc92e1da1fec99d11540490ed6131221bf33c4af6c8eabcdedcfa171054e4")):
            raw = (REPO_ROOT / rel).read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual((len(raw), hashlib.sha256(raw).hexdigest()), (size, digest))

    def test_the_baseline_is_v1_1_plus_the_guide_and_nothing_else(self):
        base = text_of(M4_BASELINE_REQUIREMENTS)
        self.assertEqual(base.replace(guide_of(base), ""), text_of("proposer/inputs/req_001_v1.1_sections_1-5.md"))

    def test_both_versions_carry_the_identical_guide(self):
        self.assertEqual(guide_of(text_of(M4_BASELINE_REQUIREMENTS)), guide_of(text_of(M4_CREATIVE_REQUIREMENTS)))

    def test_v1_2_keeps_the_four_tests_and_the_bridge_ruling(self):
        def section(rel):
            text = text_of(rel)
            return text[text.index("### The four defensibility tests"):text.index("## 3. Levels and provenance")]
        self.assertIn("**Invented Bridges and potential contradictions.**", section(M4_CREATIVE_REQUIREMENTS))
        for rel in (M4_BASELINE_REQUIREMENTS, "proposer/inputs/req_001_v1.1_sections_1-5.md"):
            self.assertEqual(section(M4_CREATIVE_REQUIREMENTS), section(rel))


class M4ConfigTests(unittest.TestCase):
    def test_five_tries_in_the_interleaved_order_with_both_locks_cleared_for_stage_2(self):
        self.assertEqual(list(COMMITTED_M4_CONFIGS), ["m4-1", "m4-2", "m4-3", "m4-4", "m4-5"])
        c, b = M4_CREATIVE_REQUIREMENTS, M4_BASELINE_REQUIREMENTS
        self.assertEqual([x.requirements_file for x in COMMITTED_M4_CONFIGS.values()], [c, b, c, b, c])
        self.assertFalse(any(x.execution_locked or x.generation_locked for x in COMMITTED_M4_CONFIGS.values()))

    def test_the_tries_differ_only_in_identity_and_instructions(self):
        same = {"evidence_root": "x", "milestone_label": "x", "file_prefix": "x", "sequence": 0, "requirements_file": "x",
                "expected_packet_sha256": None, "expected_request_body_sha256": None}
        self.assertEqual(len({repr(dataclasses.replace(x, **same)) for x in COMMITTED_M4_CONFIGS.values()}), 1)

    def test_model_settings_and_pair_equal_m3_and_the_validator_is_v3(self):
        for cfg in COMMITTED_M4_CONFIGS.values():
            for name in ("model", "max_tokens", "thinking_type", "pair", "rates"):
                self.assertEqual(getattr(cfg, name), getattr(COMMITTED_M3_CONFIG, name))
            self.assertEqual(cfg.contract, "imp-001-text-v3")

    def test_pinned_hashes_match_what_is_built_and_requests_differ_only_in_the_requirements(self):
        bodies = {}
        for cfg in COMMITTED_M4_CONFIGS.values():
            _, bundle, matches = m2_harness._prepare(cfg, cfg.pair, Path(REPO_ROOT))
            self.assertTrue(matches)
            self.assertEqual(bundle.generation_sha256, cfg.expected_request_body_sha256)
            body = json.loads(bundle.generation_bytes)
            packet = json.loads(body["messages"][0]["content"])
            self.assertEqual(packet.pop("requirements")["path"], cfg.requirements_file)
            body["messages"][0]["content"] = packet
            bodies[cfg.milestone_label] = json.dumps(body, sort_keys=True)
        self.assertEqual(len(set(bodies.values())), 1)
        self.assertEqual(len(M4_EXPECTED_HASHES), 2)

    def test_every_evidence_root_and_prefix_is_separate(self):
        configs = list(COMMITTED_CONFIGS.values())
        for i, a in enumerate(configs):
            for b in configs[i + 1:]:
                self.assertFalse(roots_overlap(a.evidence_root, b.evidence_root))
                self.assertNotEqual(a.file_prefix, b.file_prefix)

    def test_m2_and_m3_still_use_v1_0_and_have_no_shared_budget(self):
        for cfg in (COMMITTED_CONFIG, COMMITTED_M3_CONFIG):
            self.assertEqual(cfg.requirements_file, "proposer/inputs/req_001_v1.0_sections_1-5.md")
            self.assertIsNone(cfg.budget_group)

    def test_locked_copies_of_the_tries_cannot_run_or_dry_run(self):
        # Copies with a root that cannot exist: a test must never reach the real evidence folders.
        for committed in COMMITTED_M4_CONFIGS.values():
            cfg = dataclasses.replace(committed, evidence_root="", execution_locked=True, generation_locked=True)
            factory = FakeFactory()
            with self.assertRaisesRegex(HarnessStop, "locked"):
                run(cfg, api_key=FAKE_KEY, authorization_ref="T", connection_factory=factory)
            with self.assertRaisesRegex(HarnessStop, "locked"):
                dry_run(cfg, api_key=FAKE_KEY, connection_factory=factory)
            self.assertEqual(factory.created, 0)


class M4BudgetTests(unittest.TestCase):
    """The shared budget, on unlocked copies in temporary folders with a scripted connection."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name).resolve()
        self.cfgs = {}
        for key, cfg in COMMITTED_M4_CONFIGS.items():
            root = base / key
            root.mkdir()
            self.cfgs[key] = dataclasses.replace(cfg, evidence_root=str(root), execution_locked=False, generation_locked=False)
        patcher = mock.patch.object(m2_harness, "COMMITTED_CONFIGS", dict(self.cfgs))
        patcher.start()
        self.addCleanup(patcher.stop)

    def go(self, n, *plans, tokens=24000):
        self.factory = FakeFactory(count_ok(tokens), *plans)
        return run(self.cfgs[f"m4-{n}"], api_key=FAKE_KEY, authorization_ref="T", connection_factory=self.factory,
                   git_info_fn=fake_git, sleep=lambda _s: None)

    def reservation(self, n):
        return json.loads((Path(self.cfgs[f"m4-{n}"].evidence_root) / f"M4{n}_RESERVATION.json").read_text(encoding="utf-8"))

    def assert_nothing_consumed(self, n):
        self.assertEqual(list(Path(self.cfgs[f"m4-{n}"].evidence_root).iterdir()), [])
        self.assertEqual(self.factory.generation_requests(), [])

    def test_all_five_run_when_answers_are_a_normal_size_and_each_keeps_its_own_evidence(self):
        for n in range(1, 6):
            self.go(n, gen_ok(input_tokens=24000, output_tokens=25000))      # 0.596 USD each
            self.assertEqual(self.reservation(n)["requirements_file"], self.cfgs[f"m4-{n}"].requirements_file)
        budget = self.reservation(5)["budget"]
        self.assertEqual(Decimal(budget["spent_usd"]), Decimal("2.384"))
        self.assertEqual(len(budget["charged"]), 4)
        for n in range(1, 6):
            names = {p.name for p in Path(self.cfgs[f"m4-{n}"].evidence_root).iterdir()}
            self.assertTrue({f"M4{n}_OUTPUT_TEXT.txt", f"M4{n}_VERDICT.json", f"M4{n}_RESPONSE.raw"} <= names)
            self.assertTrue(all(name.startswith(f"M4{n}_") for name in names))

    def test_the_run_stops_before_the_total_could_be_exceeded(self):
        for n in (1, 2, 3):
            self.go(n, gen_ok(input_tokens=24000, output_tokens=60000))      # 1.296 USD each: 3.888 after three
        with self.assertRaisesRegex(HarnessStop, "budget stop"):
            self.go(4)
        self.assert_nothing_consumed(4)

    def test_the_limit_is_inclusive_and_one_cent_over_stops(self):
        self.go(1, gen_ok(input_tokens=24000, output_tokens=60000))
        maximum = Decimal(self.reservation(1)["input_headroom"]["bound_usd"])
        for total, ok in ((Decimal("1.296") + maximum, True), (Decimal("1.296") + maximum - Decimal("0.01"), False)):
            cfg = dataclasses.replace(self.cfgs["m4-2"], budget_total_usd=total)
            got = m2_harness._budget(cfg, {"bound_usd": str(maximum)}, REPO_ROOT, self.cfgs)
            self.assertIs(got["passed"], ok)

    def charge(self, n=1):
        return m2_harness._charge(self.cfgs[f"m4-{n}"], REPO_ROOT)

    def ceiling(self, n=1):
        return self.reservation(n)["input_headroom"]["bound_usd"]

    def edit(self, name, change):
        path = Path(self.cfgs["m4-1"].evidence_root) / name
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_the_reported_negative_output_case_is_charged_at_the_maximum(self):
        self.assertEqual(self.go(1, gen_ok(input_tokens=24000, output_tokens=-1000))["status"], "COMPLETE")
        self.go(2, gen_ok(input_tokens=24000))
        self.assertEqual(self.reservation(2)["budget"]["spent_usd"], self.ceiling())
        self.assertEqual(Decimal(self.ceiling()), Decimal("1.40"))

    def test_malformed_or_implausible_usage_is_charged_at_the_maximum(self):
        cases = [{"input_tokens": 24000, "output_tokens": v} for v in (-1, 0, True, 900.0, "900", None)]
        cases += [{"input_tokens": v, "output_tokens": 900} for v in (-1, 0, True, 24000.0, "24000", None, 19199, 30001)]
        for case in cases:
            with self.subTest(**case):
                self.setUp()
                try:
                    self.go(1, gen_ok(**case))
                    got = self.charge()
                    self.assertEqual(got["charged_usd"], self.ceiling())
                    self.assertTrue(got["basis"].startswith("reserved maximum"))
                finally:
                    self.doCleanups()

    def test_a_missing_final_count_is_never_replaced_by_the_opening_placeholder(self):
        plan = gen_ok(input_tokens=24000, output_tokens=900)
        body = plan["body"].replace(b', "usage": {"output_tokens": 900}', b"")
        self.assertNotEqual(body, plan["body"])
        self.assertEqual(self.go(1, dict(plan, body=body))["status"], "COMPLETE")
        self.assertEqual(self.charge()["charged_usd"], self.ceiling())

    def test_unexpected_cached_tokens_are_charged_at_the_maximum(self):
        plan = gen_ok(input_tokens=24000, output_tokens=900)
        for value, basis in ((0, "reported usage"), (5, "reserved maximum")):
            with self.subTest(value=value):
                self.setUp()
                try:
                    self.go(1, dict(plan, body=plan["body"].replace(b'"output_tokens": 1}', b'"output_tokens": 1, "cache_creation_input_tokens": %d}' % value)))
                    self.assertTrue(self.charge()["basis"].startswith(basis))
                finally:
                    self.doCleanups()

    def test_well_formed_usage_is_charged_at_its_calculated_cost(self):
        for tokens_in, tokens_out in ((24000, 1), (19200, 900), (30000, 64000)):
            with self.subTest(tokens_in=tokens_in, tokens_out=tokens_out):
                self.setUp()
                try:
                    self.go(1, gen_ok(input_tokens=tokens_in, output_tokens=tokens_out))
                    got = self.charge()
                    self.assertEqual(Decimal(got["charged_usd"]), Decimal(tokens_in * 4 + tokens_out * 20) / 1_000_000)
                    self.assertEqual(got["basis"], "reported usage")
                finally:
                    self.doCleanups()

    def test_usage_above_the_reserved_maximum_stops_the_next_try(self):
        self.go(1, gen_ok(input_tokens=24000, output_tokens=64001))
        with self.assertRaisesRegex(HarnessStop, "above its reserved maximum"):
            self.go(2)
        self.assert_nothing_consumed(2)

    def test_a_record_that_disagrees_with_its_reservation_stops_the_next_try(self):
        def put(*keys, value):
            def change(data):
                for key in keys[:-1]:
                    data = data[key]
                data[keys[-1]] = value
            return change
        record, reservation = "M41_RUN_RECORD.json", "M41_RESERVATION.json"
        cases = [(record, put("milestone", value="IMP-001 M4 try 2")), (record, put("reservation", "id", value="0")),
                 (record, put("reservation", "sha256", value="0")), (record, put("packet_sha256", value="0")),
                 (record, put("request_body_sha256", value="0")), (record, put("model_id", value="other")),
                 (record, put("request_parameters", "max_tokens", value=1)), (record, put("token_count", "input_tokens", value=1)),
                 (record, put("usage_output_tokens", value=1)), (record, put("raw_response_sha256", value="0")),
                 (record, put("estimated_cost", "post_response_estimate_usd", value="0.01")),
                 (record, put("estimated_cost", "post_response_estimate_usd", value=None)),
                 (reservation, put("input_headroom", "bound_usd", value="0.01")), (reservation, put("max_tokens", value=1))]
        for i, (name, change) in enumerate(cases):
            with self.subTest(case=i, name=name):
                self.setUp()
                try:
                    self.go(1, gen_ok(input_tokens=24000, output_tokens=900))
                    self.edit(name, change)
                    with self.assertRaises(HarnessStop):
                        self.go(2)
                    self.assert_nothing_consumed(2)
                finally:
                    self.doCleanups()

    def test_an_input_count_lower_than_the_raw_response_stops_the_next_try(self):
        self.go(1, gen_ok(input_tokens=24000, output_tokens=900))

        def understate(record):                                       # consistent within the record, and inside the 25% margin
            record["usage"]["input_tokens"] = record["usage_input_tokens"] = 19200
            record["estimated_cost"]["post_response_estimate_usd"] = str(Decimal(19200 * 4 + 900 * 20) / 1_000_000)
        self.edit("M41_RUN_RECORD.json", understate)
        with self.assertRaisesRegex(HarnessStop, "does not agree.*usage in the raw response"):
            self.go(2)
        self.assert_nothing_consumed(2)

    def test_a_missing_or_altered_raw_response_stops_the_next_try(self):
        self.go(1, gen_ok(input_tokens=24000, output_tokens=900))
        raw = Path(self.cfgs["m4-1"].evidence_root) / "M41_RESPONSE.raw"
        for change in (lambda: raw.write_bytes(raw.read_bytes() + b" "), raw.unlink):
            change()
            with self.assertRaises(HarnessStop):
                self.go(2)
            self.assert_nothing_consumed(2)

    def test_an_unclear_ending_is_charged_at_its_maximum(self):
        self.go(1, gen_ok(truncate=True))
        self.go(2, gen_ok())
        self.assertEqual(self.reservation(2)["budget"]["spent_usd"], self.reservation(1)["input_headroom"]["bound_usd"])

    def test_tries_run_in_order(self):
        with self.assertRaisesRegex(HarnessStop, "has not finished"):
            self.go(2)
        self.assert_nothing_consumed(2)

    def test_an_earlier_try_without_a_run_record_or_with_an_unreadable_one_stops_the_next(self):
        self.go(1, gen_ok())
        record = Path(self.cfgs["m4-1"].evidence_root) / "M41_RUN_RECORD.json"
        for data in (b"{", b"{}", b"[]", None):
            record.unlink()
            if data is not None:
                record.write_bytes(data)
            with self.subTest(data=data), self.assertRaises(HarnessStop):
                self.go(2)
            self.assert_nothing_consumed(2)

    def test_a_finished_try_can_never_be_repeated(self):
        self.go(1, gen_ok())
        with self.assertRaises(m2_harness.EvidenceError):
            self.go(1, gen_ok())


if __name__ == "__main__":
    unittest.main()
