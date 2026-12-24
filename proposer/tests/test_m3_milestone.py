"""AUTH-021: milestone-aware harness integration (IMP-001 M3.1).

Everything here is synthetic. Evidence roots are temporary directories, the provider is a scripted
fake connection, and the only characters read are the development cards in dev_data/prop001. No test
touches the real evidence directory, a private file or the network. No test reads, replays or
re-evaluates any M2 output.

Mechanical validity is the only thing a VALID verdict means anywhere in this file.
"""

from __future__ import annotations

import contextlib
import dataclasses
import hashlib
import inspect
import io
import os
import unittest
from decimal import Decimal
from pathlib import Path
from unittest import mock

from proposer import m2_config, m2_evidence, m2_harness
from proposer.m2_config import (COMMITTED_CONFIG, COMMITTED_CONFIGS, COMMITTED_M3_CONFIG, COMMITTED_M4_CONFIGS,
                                EXPECTED_PACKET_SHA256, roots_overlap)
from proposer.m2_evidence import (EvidenceError, EvidenceStore, ForeignMilestoneArtifacts, RESERVATION_NAME, ReservationExists)
from proposer.m2_harness import BILLING_ADDENDUM, HarnessStop, RUN_RECORD, dry_run, run
from proposer.m2_request import SpendGuardError, cost_report
from proposer.m2_validate import CONTRACT_LEGACY, CONTRACT_V2, CONTRACTS
from proposer.packet import REPO_ROOT
from proposer.tests.m2_support import (FAKE_KEY, FakeFactory, M2TestCase, VERIFIED_RATES, count_ok, gen_ok, load_cards,
                                       no_fusion_text, proposal_text)

M2_ROOT = r"C:\Users\User\WorldCraft-Evidence\imp-001-m2"
M3_ROOT = r"C:\Users\User\WorldCraft-Evidence\imp-001-m3"
M3_PACKET_SHA256 = "d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d"
M3_PAIR = ("pell_dunmore", "tamsin_vey")


def multiline_no_fusion(card_a, card_b):
    """A no-fusion report whose candidates use the multi-line layout: VALID under v2, INVALID under legacy."""
    ids = f"{card_a.properties[0].id}, {card_b.properties[0].id}"
    cands = "\n".join(f"CANDIDATE {i}: mechanism number {i} is different\nFailed test(s): 2, 3\nProperty ids: {ids}" for i in (1, 2, 3))
    return no_fusion_text(card_a, card_b, 3, cands=cands)


class M3TestCase(M2TestCase):
    def setUp(self):
        super().setUp()
        self.m3 = dataclasses.replace(COMMITTED_M3_CONFIG, evidence_root=self.root, rates=VERIFIED_RATES,
                                      retry_delay_seconds=0.0, execution_locked=False, generation_locked=False)
        self.cards3 = load_cards(*M3_PAIR)

    def run3(self, text, cfg=None, stop="end_turn", **gen):
        factory = FakeFactory(count_ok(), gen_ok(text, stop_reason=stop, **gen))
        out = run(cfg or self.m3, **self.run_kwargs(factory))
        return out, factory

    def verdict3(self):
        return self.read_json("M3_VERDICT.json")


# --- criterion 4: M2 is pinned field for field and constant for constant -------------------

class M2IsPinned(unittest.TestCase):
    def test_committed_m2_config_values(self):
        c = COMMITTED_CONFIG
        self.assertEqual(c.evidence_root, M2_ROOT)
        self.assertEqual((c.model, c.max_tokens, c.pair, c.thinking_type), ("claude-opus-5-5", 64000, ("ilse_marrow", "sable_quillon"), "adaptive"))
        self.assertEqual((str(c.spend_cap_usd), str(c.prepaid_backstop_usd)), ("2.00", "5"))
        self.assertEqual((c.api_host, c.api_version, c.messages_path, c.count_tokens_path),
                         ("api.anthropic.com", "2023-06-01", "/v1/messages", "/v1/messages/count_tokens"))
        self.assertEqual((c.max_retries, c.retry_delay_seconds, c.connect_timeout_seconds, c.read_timeout_seconds), (2, 5.0, 30.0, 300.0))
        self.assertEqual(c.recorded_request_headers, ("anthropic-version", "content-type", "accept"))
        self.assertEqual(c.expected_packet_sha256, "de29933eff89bf0803473c305cca9d549e11728f96e4209fb6a72e3a4822b060")
        self.assertEqual(EXPECTED_PACKET_SHA256, c.expected_packet_sha256)
        self.assertEqual(m2_config.HARNESS_VERSION, "imp-001-m2-harness/1.0.0")

    def test_m2_identity_defaults_reproduce_m2_exactly(self):
        c = COMMITTED_CONFIG
        self.assertEqual((c.milestone_label, c.file_prefix, c.record_type_prefix, c.contract),
                         ("IMP-001 M2", "M2_", "imp-001-m2", "imp-001-m2"))
        self.assertEqual(c.contract, CONTRACT_LEGACY)
        self.assertFalse(c.execution_locked)
        self.assertFalse(c.record_milestone_identity)

    def test_module_constants_keep_their_m2_values(self):
        self.assertEqual(RESERVATION_NAME, "M2_RESERVATION.json")
        self.assertEqual(m2_evidence.ARTIFACT_PREFIX, "M2_")
        self.assertEqual(m2_evidence.NON_ATTEMPT_PREFIX, "M2_DRYRUN_")
        self.assertEqual(RUN_RECORD, "M2_RUN_RECORD.json")
        self.assertEqual(BILLING_ADDENDUM, "M2_BILLING_ADDENDUM.json")


# --- criterion 5: the M3 configuration ----------------------------------------------------

class M3Config(unittest.TestCase):
    def test_values(self):
        c, m2 = COMMITTED_M3_CONFIG, COMMITTED_CONFIG
        self.assertEqual((c.milestone_label, c.file_prefix, c.record_type_prefix, c.contract),
                         ("IMP-001 M3", "M3_", "imp-001-m3", "imp-001-text-v2"))
        self.assertEqual(c.contract, CONTRACT_V2)
        self.assertEqual(c.evidence_root, M3_ROOT)
        self.assertEqual(c.pair, M3_PAIR)
        self.assertTrue(c.record_milestone_identity)
        for name in ("model", "max_tokens", "thinking_type", "spend_cap_usd", "prepaid_backstop_usd", "max_retries",
                     "retry_delay_seconds", "connect_timeout_seconds", "read_timeout_seconds", "api_host", "api_version",
                     "messages_path", "count_tokens_path", "recorded_request_headers"):
            self.assertEqual(getattr(c, name), getattr(m2, name), name)
        self.assertEqual((c.rates.input_per_mtok, c.rates.output_per_mtok, c.rates.source),
                         (m2.rates.input_per_mtok, m2.rates.output_per_mtok, m2.rates.source))
        self.assertEqual(c.rates.verified_on, "2026-12-06")
        self.assertIs(c.rates.verified, True)

    def test_the_pinned_packet_hash_is_what_the_unmodified_packet_builder_produces(self):
        self.assertEqual(COMMITTED_M3_CONFIG.expected_packet_sha256, M3_PACKET_SHA256)
        recomputed = m2_harness._packet(M3_PAIR, Path(REPO_ROOT)).packet_sha256
        self.assertEqual(recomputed, M3_PACKET_SHA256)
        self.assertNotEqual(M3_PACKET_SHA256, EXPECTED_PACKET_SHA256)

    def test_committed_configurations_are_a_closed_registry(self):
        self.assertEqual(dict(COMMITTED_CONFIGS), {"m2": COMMITTED_CONFIG, "m3": COMMITTED_M3_CONFIG, **COMMITTED_M4_CONFIGS})
        with self.assertRaises(TypeError):
            COMMITTED_CONFIGS["m4"] = COMMITTED_CONFIG


# --- criterion 6: the execution lock ------------------------------------------------------

class LockTests(M3TestCase):
    def locked(self):
        return dataclasses.replace(self.m3, execution_locked=True)

    def test_dry_run_and_run_stop_on_the_lock_with_or_without_a_key_and_touch_nothing(self):
        for key in (FAKE_KEY, ""):
            for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
                factory = FakeFactory()
                with self.subTest(fn=fn.__name__, key=bool(key)):
                    with self.assertRaises(HarnessStop) as ctx:
                        fn(self.locked(), api_key=key, connection_factory=factory, git_info_fn=lambda r: {}, **kw)
                    self.assertIn("lock", str(ctx.exception).lower())
                    self.assertNotIn("no API key", str(ctx.exception))
                    self.assertEqual((factory.connect_attempts, factory.created, factory.requests), (0, 0, []))
                    self.assertEqual(self.files(), [])

    def test_a_locked_stop_precedes_the_token_count(self):
        factory = FakeFactory(count_ok())
        with self.assertRaises(HarnessStop):
            dry_run(self.locked(), api_key=FAKE_KEY, connection_factory=factory)
        self.assertEqual(factory.connect_attempts, 0)

    def test_no_function_signature_can_lift_the_lock(self):
        for fn in (dry_run, run):
            self.assertNotIn("lock", " ".join(inspect.signature(fn).parameters))


# --- criteria 7, 8: contract dispatch, identity recording, malformed output ----------------

class ContractDispatch(M3TestCase):
    def test_a_complete_m3_run_is_validated_under_v2_and_recorded_as_m3(self):
        text = multiline_no_fusion(*self.cards3)
        out, _ = self.run3(text)
        self.assertEqual(out["valid"], "VALID")
        self.assertEqual(self.verdict3()["valid"]["outcome_type"], "no-fusion")
        for name in self.files():
            self.assertTrue(name.startswith("M3_"), name)
        self.assertFalse([n for n in self.files() if n.startswith("M2_")])
        self.assertEqual(self.read_json("M3_RESERVATION.json")["record_type"], "imp-001-m3-reservation/1")
        for name, rtype in (("M3_RESERVATION.json", "imp-001-m3-reservation/1"), ("M3_RUN_RECORD.json", "imp-001-m3-run-record/1"),
                            ("M3_VERDICT.json", "imp-001-m3-verdict/1"), ("M3_BILLING_ADDENDUM.json", "imp-001-m3-billing-addendum/1")):
            rec = self.read_json(name)
            self.assertEqual(rec["record_type"], rtype)
        for name in ("M3_RESERVATION.json", "M3_RUN_RECORD.json", "M3_VERDICT.json"):
            rec = self.read_json(name)
            self.assertEqual((rec["milestone"], rec["contract"]), ("IMP-001 M3", "imp-001-text-v2"), name)
        self.assertEqual(self.read_json("M3_RUN_RECORD.json")["billed_cost_addendum"]["file"], "M3_BILLING_ADDENDUM.json")
        self.assertEqual(self.read_json("M3_RUN_RECORD.json")["reservation"]["file"], "M3_RESERVATION.json")
        self.assertIn("M3_REVIEW_NO_FUSION_REPORT.json", self.files())

    def test_the_same_text_is_invalid_under_the_legacy_contract(self):
        text = multiline_no_fusion(*self.cards3)
        out, _ = self.run3(text, cfg=dataclasses.replace(self.m3, contract=CONTRACT_LEGACY))
        self.assertEqual(out["valid"], "INVALID")

    def test_the_dry_run_report_records_milestone_and_contract(self):
        factory = FakeFactory(count_ok())
        report = dry_run(self.m3, api_key=FAKE_KEY, connection_factory=factory, git_info_fn=lambda r: {})
        self.assertTrue(report["report_file"].startswith("M3_DRYRUN_"))
        self.assertEqual(report["record_type"], "imp-001-m3-dry-run/1")
        self.assertEqual((report["milestone"], report["contract"]), ("IMP-001 M3", "imp-001-text-v2"))
        self.assertTrue(report["packet_sha256_matches_expected"])

    def test_a_dry_run_report_does_not_block_the_milestone(self):
        dry_run(self.m3, api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()), git_info_fn=lambda r: {})
        self.assertEqual(EvidenceStore(Path(self.root), FAKE_KEY, file_prefix="M3_").attempt_artifacts(), [])

    def test_m2_records_gain_no_keys(self):
        a, b = load_cards()
        factory = FakeFactory(count_ok(), gen_ok(no_fusion_text(a, b)))
        run(self.cfg, **self.run_kwargs(factory))
        for name in ("M2_RUN_RECORD.json", "M2_VERDICT.json"):
            rec = self.read_json(name)
            self.assertNotIn("milestone", rec, name)
            self.assertNotIn("contract", rec, name)
        res = self.read_json("M2_RESERVATION.json")
        self.assertEqual(res["milestone"], "IMP-001 M2")
        self.assertNotIn("contract", res)
        self.assertEqual((self.read_json("M2_RUN_RECORD.json")["record_type"], self.read_json("M2_VERDICT.json")["record_type"],
                          res["record_type"], self.read_json("M2_BILLING_ADDENDUM.json")["record_type"]),
                         ("imp-001-m2-run-record/1", "imp-001-m2-verdict/1", "imp-001-m2-reservation/1", "imp-001-m2-billing-addendum/1"))

    def test_the_m2_dry_run_report_gains_no_keys(self):
        report = dry_run(self.cfg, api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()), git_info_fn=lambda r: {})
        self.assertEqual(report["record_type"], "imp-001-m2-dry-run/1")
        self.assertNotIn("milestone", report)
        self.assertNotIn("contract", report)
        self.assertTrue(report["report_file"].startswith("M2_DRYRUN_"))


class MalformedSuccessorOutput(M3TestCase):
    def assert_invalid(self, text, stop="end_turn"):
        out, _ = self.run3(text, stop=stop)
        self.assertEqual(out["valid"], "INVALID")
        self.assertTrue(self.verdict3()["valid"]["failed_checks"])
        self.assertFalse([n for n in self.files() if n.startswith("M3_REVIEW_")], self.files())
        return self.verdict3()["valid"]["failed_checks"]

    def test_a_missing_section(self):
        self.assert_invalid(no_fusion_text(*self.cards3, stmt=None))

    def test_a_bad_levels_line(self):
        self.assert_invalid(proposal_text(*self.cards3, levels="DECLARED LEVELS: shared structure high; emergence low"))

    def test_an_unknown_property_id(self):
        cands = "\n".join(f"CANDIDATE {i}: mechanism number {i} is different; failed test(s): 2; property ids: no.such.id" for i in (1, 2, 3))
        self.assert_invalid(no_fusion_text(*self.cards3, 3, cands=cands))

    def test_a_truncated_stop_reason(self):
        failed = self.assert_invalid(multiline_no_fusion(*self.cards3), stop="max_tokens")
        self.assertIn("complete_output", failed)


class UnknownContract(M3TestCase):
    def test_an_unknown_contract_stops_before_any_connection_or_write(self):
        bad = dataclasses.replace(self.m3, contract="imp-001-text-v9")
        for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
            factory = FakeFactory(count_ok())
            with self.subTest(fn=fn.__name__):
                with self.assertRaises(HarnessStop) as ctx:
                    fn(bad, api_key=FAKE_KEY, connection_factory=factory, **kw)
                self.assertIn("contract", str(ctx.exception))
                self.assertEqual((factory.connect_attempts, factory.created), (0, 0))
                self.assertEqual(self.files(), [])

    def test_every_known_contract_is_accepted_by_the_check(self):
        for contract in CONTRACTS:
            m2_harness._assert_contract_known(dataclasses.replace(self.m3, contract=contract))


# --- criteria 10, 16: isolation -----------------------------------------------------------

class IsolationTests(M3TestCase):
    def setUp(self):
        super().setUp()
        self.root_b = os.path.join(self.tmp, "evidence_m3")
        os.mkdir(self.root_b)

    def test_an_m2_reservation_does_not_block_m3_in_its_own_root(self):
        EvidenceStore(Path(self.root), FAKE_KEY).reserve({"pair": ["a", "b"]})
        m3 = EvidenceStore(Path(self.root_b), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3")
        m3.assert_milestone_open()
        m3.reserve({"pair": ["a", "b"]})
        self.assertEqual(os.listdir(self.root_b), ["M3_RESERVATION.json"])

    def test_an_m3_reservation_does_not_block_m2_in_its_own_root(self):
        EvidenceStore(Path(self.root_b), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3").reserve({"pair": ["a", "b"]})
        EvidenceStore(Path(self.root), FAKE_KEY).reserve({"pair": ["a", "b"]})
        self.assertEqual(os.listdir(self.root), ["M2_RESERVATION.json"])

    def test_an_m3_reservation_blocks_a_second_m3_run_and_names_m3(self):
        out, _ = self.run3(multiline_no_fusion(*self.cards3))
        factory = FakeFactory(count_ok())
        with self.assertRaises(ReservationExists) as ctx:
            run(self.m3, **self.run_kwargs(factory))
        self.assertIn("IMP-001 M3 is blocked", str(ctx.exception))
        self.assertEqual(factory.created, 0)

    def test_an_m3_store_refuses_a_root_holding_m2_attempt_artifacts(self):
        Path(self.root, "M2_RUN_RECORD.json").write_bytes(b"{}")
        store = EvidenceStore(Path(self.root), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3")
        for call in (store.assert_milestone_open, store.assert_no_foreign_artifacts, lambda: store.reserve({"pair": []})):
            with self.assertRaises(ForeignMilestoneArtifacts):
                call()
        self.assertEqual(os.listdir(self.root), ["M2_RUN_RECORD.json"])

    def test_the_harness_refuses_an_m3_run_in_a_root_holding_m2_artifacts(self):
        Path(self.root, "M2_RESERVATION.json").write_bytes(b"{")
        for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
            factory = FakeFactory(count_ok())
            with self.assertRaises(ForeignMilestoneArtifacts):
                fn(self.m3, api_key=FAKE_KEY, connection_factory=factory, **kw)
            self.assertEqual(factory.created, 0)
        self.assertEqual(os.listdir(self.root), ["M2_RESERVATION.json"])

    def test_dry_run_reports_of_the_other_milestone_do_not_count_as_foreign(self):
        Path(self.root, "M2_DRYRUN_20261201T000000Z.json").write_bytes(b"{}")
        EvidenceStore(Path(self.root), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3").assert_milestone_open()

    def test_m2_behaves_as_at_the_baseline_in_a_root_holding_m3_attempt_artifacts(self):
        """AUTH-021 R2: the foreign-artifact guard never applies to M2, so M2 is exactly what it was at 9d97dbe."""
        for name in ("M3_RESERVATION.json", "M3_RUN_RECORD.json", "M3_ATTEMPT_1_START.json"):
            Path(self.root, name).write_bytes(b"{}")
        store = EvidenceStore(Path(self.root), FAKE_KEY)
        self.assertEqual(store.foreign_artifacts(), [])
        store.assert_no_foreign_artifacts()
        store.assert_milestone_open()                              # M3_ files are not M2 attempt artifacts
        self.assertEqual(store.attempt_artifacts(), [])
        report = dry_run(self.cfg, api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()), git_info_fn=lambda r: {})
        self.assertEqual(report["milestone_blocked_by_existing_artifacts"], [])
        self.assertEqual(report["status"], "COMPLETE")
        rid, _ = store.reserve({"pair": ["a", "b"]})
        self.assertTrue(rid)
        self.assertIn("M2_RESERVATION.json", self.files())

    def test_m2_run_proceeds_in_a_root_holding_m3_attempt_artifacts(self):
        Path(self.root, "M3_RESERVATION.json").write_bytes(b"{}")
        a, b = load_cards()
        out = run(self.cfg, **self.run_kwargs(FakeFactory(count_ok(), gen_ok(no_fusion_text(a, b)))))
        self.assertEqual(out["status"], "COMPLETE")
        self.assertEqual(out["valid"], "VALID")

    def test_m3_still_rejects_every_kind_of_foreign_attempt_artifact(self):
        store = EvidenceStore(Path(self.root), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3")
        for name in ("M2_RESERVATION.json", "M2_RUN_RECORD.json", "M2_ATTEMPT_1_OUTCOME.json", "M4_RESERVATION.json"):
            with self.subTest(name=name):
                path = Path(self.root, name)
                path.write_bytes(b"{}")
                self.assertEqual(store.foreign_artifacts(), [name])
                with self.assertRaises(ForeignMilestoneArtifacts):
                    store.assert_milestone_open()
                os.unlink(path)

    def test_a_store_writes_only_names_with_its_own_prefix(self):
        store = EvidenceStore(Path(self.root), FAKE_KEY, file_prefix="M3_", milestone="IMP-001 M3")
        with self.assertRaises(EvidenceError):
            store.write_once("M2_X.json", b"{}")
        store.write_once("M3_X.json", b"{}")

    def test_the_harness_refuses_a_root_that_overlaps_another_committed_root(self):
        for root in (M2_ROOT, M2_ROOT.upper(), M2_ROOT + "\\", M2_ROOT.replace("\\", "/"), M2_ROOT + r"\nested",
                     r"C:\Users\User\WorldCraft-Evidence", r"C:\Users\User"):
            for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
                factory = FakeFactory(count_ok())
                with self.subTest(root=root, fn=fn.__name__):
                    with self.assertRaises(HarnessStop) as ctx:
                        fn(dataclasses.replace(self.m3, evidence_root=root), api_key=FAKE_KEY, connection_factory=factory, **kw)
                    self.assertIn("overlap", str(ctx.exception))
                    self.assertEqual(factory.created, 0)
        for root in (M3_ROOT, M3_ROOT + r"\sub"):
            with self.subTest(root=root), self.assertRaises(HarnessStop):
                dry_run(dataclasses.replace(self.cfg, evidence_root=root), api_key=FAKE_KEY, connection_factory=FakeFactory())

    def test_the_harness_refuses_a_root_that_reaches_another_milestones_root_through_parent_components(self):
        sneaky_for_m3 = (M3_ROOT + r"\..\imp-001-m2", M3_ROOT + r"\..\IMP-001-M2\nested", M2_ROOT.replace("imp-001-m2", "x") + r"\..\imp-001-m2",
                         M3_ROOT + "\\..\\..\\WorldCraft-Evidence\\imp-001-m2\\", (M3_ROOT + r"\..\imp-001-m2").replace("\\", "/"))
        for root in sneaky_for_m3:
            for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
                factory = FakeFactory(count_ok())
                with self.subTest(root=root, fn=fn.__name__):
                    with self.assertRaises(HarnessStop) as ctx:
                        fn(dataclasses.replace(self.m3, evidence_root=root), api_key=FAKE_KEY, connection_factory=factory, **kw)
                    self.assertIn("overlap", str(ctx.exception))
                    self.assertEqual(factory.created, 0)
        sneaky_for_m2 = (M2_ROOT + r"\..\imp-001-m3", M2_ROOT + r"\..\imp-001-m3\sub", M2_ROOT + r"\..")
        for root in sneaky_for_m2:
            with self.subTest(root=root), self.assertRaises(HarnessStop):
                dry_run(dataclasses.replace(self.cfg, evidence_root=root), api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()))

    def test_the_committed_roots_do_not_overlap_each_other(self):
        self.assertFalse(roots_overlap(M2_ROOT, M3_ROOT))
        self.assertFalse(roots_overlap(COMMITTED_CONFIG.evidence_root, COMMITTED_M3_CONFIG.evidence_root))

    def test_temporary_roots_do_not_trip_the_guard(self):
        out, _ = self.run3(multiline_no_fusion(*self.cards3))
        self.assertEqual(out["status"], "COMPLETE")


class RootComparisonIsPlatformIndependent(unittest.TestCase):
    """Windows-path roots are compared as Windows paths on every platform, including the Linux CI runner."""

    def test_overlap_cases(self):
        cases = [
            (M2_ROOT, M2_ROOT, True),
            (M2_ROOT, M2_ROOT.lower(), True),
            (M2_ROOT, M2_ROOT + "\\", True),
            (M2_ROOT, M2_ROOT.replace("\\", "/"), True),
            (M2_ROOT, M2_ROOT + r"\nested\deeper", True),
            (M2_ROOT + r"\nested", M2_ROOT, True),
            (r"C:\Users\User\WorldCraft-Evidence", M2_ROOT, True),
            (M2_ROOT, M3_ROOT, False),
            (M2_ROOT, r"C:\Users\User\WorldCraft-Evidence\imp-001-m22", False),
            (M3_ROOT, r"C:\Users\User\WorldCraft-Evidence\imp-001-m3-other", False),
            (M2_ROOT, r"D:\Users\User\WorldCraft-Evidence\imp-001-m2", False),
            (M2_ROOT, "/tmp/evidence", False),
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(roots_overlap(a, b), expected)
                self.assertEqual(roots_overlap(b, a), expected)

    def test_parent_components_cannot_bypass_the_comparison(self):
        cases = [
            (M3_ROOT + r"\..\imp-001-m2", M2_ROOT, True),                       # resolves to the M2 root
            (M3_ROOT + r"\..\imp-001-m2", M3_ROOT, True),                       # still starts inside the M3 root as written
            (M3_ROOT + r"\..\IMP-001-M2\nested", M2_ROOT, True),                # case and nesting after resolution
            (r"C:\Users\User\WorldCraft-Evidence\x\..\imp-001-m2", M2_ROOT, True),
            ((M3_ROOT + r"\..\imp-001-m2").replace("\\", "/"), M2_ROOT, True),  # forward slashes
            (M2_ROOT + "\\..\\", M2_ROOT, True),                                # the parent contains the root
            (M2_ROOT + r"\..\..", M3_ROOT, True),                               # climbs above both
            (r"C:\Users\User\WorldCraft-Evidence\other\..\elsewhere", M2_ROOT, False),   # genuinely separate despite ".."
            (r"C:\Users\User\WorldCraft-Evidence\other\..\elsewhere", M3_ROOT, False),
            (M2_ROOT + r"\nested\..\..\..\..\..\..\..\..\tmp\x", M3_ROOT, False),        # resolves to a drive-root path, not under either
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(roots_overlap(a, b), expected)
                self.assertEqual(roots_overlap(b, a), expected)

    def test_the_comparison_is_the_same_when_platform_os_path_is_posix(self):
        """Simulates the Linux runner: with os.path swapped for posixpath every answer is unchanged."""
        import posixpath
        cases = [(M2_ROOT, M2_ROOT.upper()), (M2_ROOT, M2_ROOT + "\\"), (M2_ROOT, M3_ROOT), (M3_ROOT + r"\..\imp-001-m2", M2_ROOT),
                 (M2_ROOT + r"\..\imp-001-m3", M3_ROOT), (r"C:\Users\User\WorldCraft-Evidence\other\..\elsewhere", M2_ROOT)]
        expected = [roots_overlap(a, b) for a, b in cases]
        with mock.patch.object(os, "path", posixpath):
            self.assertEqual([roots_overlap(a, b) for a, b in cases], expected)
        self.assertEqual(expected, [True, True, False, True, True, False])

    def test_the_comparison_does_not_depend_on_platform_os_path(self):
        for fn in (m2_config._windows_parts, m2_config.roots_overlap, m2_config._is_prefix_either_way):
            self.assertNotIn("os.path", inspect.getsource(fn))
        self.assertIn("PureWindowsPath", inspect.getsource(m2_config._windows_parts))
        self.assertIn("ntpath.normpath", inspect.getsource(m2_config.roots_overlap))


# --- criterion 11: selection --------------------------------------------------------------

class SelectionTests(unittest.TestCase):
    def main(self, argv, env=None):
        err = io.StringIO()
        with mock.patch.dict(os.environ, env or {}, clear=False) as e:
            if not (env and "ANTHROPIC_API_KEY" in env):
                e.pop("ANTHROPIC_API_KEY", None)
            with contextlib.redirect_stderr(err), mock.patch("socket.create_connection", side_effect=AssertionError("network")):
                code = m2_harness.main(argv)
        return code, err.getvalue()

    def resolved(self, argv, env=None):
        with mock.patch.object(m2_harness, "dry_run", return_value={}) as d, mock.patch.object(m2_harness, "run", return_value={}) as r:
            with mock.patch.dict(os.environ, env or {}, clear=False):
                with contextlib.redirect_stdout(io.StringIO()):
                    m2_harness.main(argv)
        called = d if d.called else r
        return called.call_args.args[0]

    def test_the_default_resolves_to_the_m2_configuration(self):
        self.assertIs(self.resolved(["dry-run"]), COMMITTED_CONFIG)
        self.assertIs(self.resolved(["run", "--authorization-ref", "T"]), COMMITTED_CONFIG)
        self.assertIs(self.resolved(["dry-run", "--milestone", "m2"]), COMMITTED_CONFIG)

    def test_milestone_m3_resolves_to_the_m3_configuration(self):
        self.assertIs(self.resolved(["dry-run", "--milestone", "m3"]), COMMITTED_M3_CONFIG)
        self.assertIs(self.resolved(["run", "--authorization-ref", "T", "--milestone", "m3"]), COMMITTED_M3_CONFIG)

    def test_the_default_still_reports_a_missing_key(self):
        code, err = self.main(["dry-run"])
        self.assertEqual(code, 2)
        self.assertIn("no API key", err)

    def test_the_documented_invocation_is_per_subcommand(self):
        self.assertIs(self.resolved(["dry-run", "--milestone", "m3"]), COMMITTED_M3_CONFIG)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            m2_harness.main(["--milestone", "m3", "dry-run"])
        self.assertIn("dry-run --milestone m3", m2_harness.__doc__)

    def test_an_unknown_milestone_is_rejected_by_the_parser(self):
        for value in ("m4", "M3", "", "m2,m3"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                m2_harness.main(["dry-run", "--milestone", value])

    def test_no_option_or_environment_variable_reaches_the_configuration(self):
        for opt in ("--root", "--evidence-root", "--pair", "--packet-sha256", "--contract", "--model", "--max-tokens",
                    "--spend-cap", "--rates", "--unlock", "--execution-locked"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                m2_harness.main(["dry-run", opt, "x"])
        env = {name: "x" for name in ("EVIDENCE_ROOT", "WORLDCRAFT_EVIDENCE_ROOT", "M3_UNLOCK", "IMP001_CONTRACT", "M2_PAIR")}
        self.assertIs(self.resolved(["dry-run", "--milestone", "m3"], env), COMMITTED_M3_CONFIG)
        self.assertEqual(inspect.getsource(m2_harness).count("os.environ"), 1)
        self.assertEqual(COMMITTED_M3_CONFIG.evidence_root, M3_ROOT)


# --- criterion 17: no new deletion or rename calls ----------------------------------------

class NoDeletionCalls(unittest.TestCase):
    def test_the_scanned_modules_still_contain_no_deletion_or_rename_calls(self):
        for module in ("m2_evidence", "m2_harness", "m2_provider", "m2_request", "m2_validate", "m2_config"):
            text = Path(REPO_ROOT, "proposer", f"{module}.py").read_text(encoding="utf-8")
            for forbidden in ("rmtree", ".unlink(", "os.remove", "os.rename", "shutil.move", "os.replace"):
                if module == "m2_evidence" and forbidden == ".unlink(":
                    continue
                self.assertNotIn(forbidden, text, f"{module} contains {forbidden}")
        self.assertEqual(Path(REPO_ROOT, "proposer", "m2_evidence.py").read_text(encoding="utf-8").count("os.unlink("), 1)


# --- AUTH-022 Gate A: generation lock, request-body pin, headroom, retry boundaries ----------
# Every behavior test below sets both locks explicitly; only test_m3_committed_state.py reads the committed lock state.

M3_REQUEST_BODY_SHA256 = "0dc07145c4cbd2cac85c675a4c10d0227d91e5ff1a6d05be851e9fa11c68e22f"
M3_REQUEST_BODY_BYTES = 51187


def other_hex_digit(sha: str) -> str:
    return sha[:-1] + ("0" if sha[-1] != "0" else "1")


class ObservingFactory(FakeFactory):
    """Records which files existed in the evidence root each time a connection was requested."""

    def __init__(self, root, *plans):
        super().__init__(*plans)
        self.root, self.listings = root, []

    def __call__(self, host, timeout):
        self.listings.append(sorted(os.listdir(self.root)))
        return super().__call__(host, timeout)


class GenerationLockTests(M3TestCase):
    def gen_locked(self, execution_locked=False):
        return dataclasses.replace(self.m3, execution_locked=execution_locked, generation_locked=True)

    def test_run_stops_on_the_generation_lock_before_anything_else(self):
        for key in (FAKE_KEY, ""):
            factory = FakeFactory(count_ok())
            with self.subTest(key=bool(key)), \
                    mock.patch.object(m2_harness, "verify_root") as verify, mock.patch.object(m2_harness, "_prepare") as prepare:
                with self.assertRaises(HarnessStop) as ctx:
                    run(self.gen_locked(), api_key=key, authorization_ref="T", connection_factory=factory, git_info_fn=lambda r: {})
                self.assertIn("generation-locked", str(ctx.exception))
                self.assertNotIn("no API key", str(ctx.exception))
                self.assertEqual((factory.connect_attempts, factory.created, factory.requests), (0, 0, []))
                self.assertEqual(self.files(), [])
                verify.assert_not_called()
                prepare.assert_not_called()

    def test_the_generation_lock_is_reported_ahead_of_the_execution_lock(self):
        with self.assertRaises(HarnessStop) as ctx:
            run(self.gen_locked(execution_locked=True), api_key=FAKE_KEY, authorization_ref="T", connection_factory=FakeFactory())
        self.assertIn("generation-locked", str(ctx.exception))

    def test_an_execution_lock_alone_still_stops_run_and_dry_run(self):
        cfg = dataclasses.replace(self.m3, execution_locked=True, generation_locked=False)
        for fn, kw in ((dry_run, {}), (run, {"authorization_ref": "T"})):
            with self.subTest(fn=fn.__name__), self.assertRaises(HarnessStop) as ctx:
                fn(cfg, api_key=FAKE_KEY, connection_factory=FakeFactory(), **kw)
            self.assertIn("execution-locked", str(ctx.exception))

    def test_dry_run_does_not_consult_the_generation_lock(self):
        factory = FakeFactory(count_ok())
        report = dry_run(self.gen_locked(), api_key=FAKE_KEY, connection_factory=factory, git_info_fn=lambda r: {})
        self.assertEqual(report["status"], "COMPLETE")
        self.assertEqual((factory.created, factory.paths(), factory.generation_requests()), (1, [m2_config.COMMITTED_CONFIG.count_tokens_path], []))


class DryRunUnderTheGenerationLock(M3TestCase):
    def committed_dry_run_cfg(self):
        return dataclasses.replace(COMMITTED_M3_CONFIG, evidence_root=self.root, execution_locked=False, generation_locked=True)

    def test_the_dry_run_report_carries_the_m3_pins_and_headroom(self):
        factory = FakeFactory(count_ok(15000))
        report = dry_run(self.committed_dry_run_cfg(), api_key=FAKE_KEY, connection_factory=factory, git_info_fn=lambda r: {})
        names = self.files()
        self.assertEqual(len(names), 1)
        self.assertTrue(names[0].startswith("M3_DRYRUN_"))
        saved = self.read_json(names[0])
        self.assertEqual(saved["status"], "COMPLETE")
        self.assertIs(saved["generation_request_sent"], False)
        self.assertEqual(saved["cost_report"]["rates_verified_on"], "2026-12-06")
        self.assertIs(saved["packet_sha256_matches_expected"], True)
        self.assertIs(saved["request_body_sha256_matches_expected"], True)
        self.assertEqual(saved["request_body_sha256"], M3_REQUEST_BODY_SHA256)
        self.assertIs(saved["input_headroom"]["passed"], True)
        self.assertEqual((saved["input_headroom"]["factor"], saved["input_headroom"]["counted_input_tokens"],
                          saved["input_headroom"]["cap_usd"]), ("1.25", 15000, "2.00"))
        self.assertEqual(report["report_file"], names[0])
        self.assertEqual((factory.created, factory.generation_requests()), (1, []))

    def test_a_changed_pin_is_recorded_as_false_and_the_dry_run_still_completes(self):
        cfg = dataclasses.replace(self.committed_dry_run_cfg(), expected_request_body_sha256=other_hex_digit(M3_REQUEST_BODY_SHA256))
        report = dry_run(cfg, api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()), git_info_fn=lambda r: {})
        self.assertIs(report["request_body_sha256_matches_expected"], False)
        self.assertEqual(report["status"], "COMPLETE")

    def test_a_dry_run_over_the_headroom_reports_passed_false(self):
        report = dry_run(self.committed_dry_run_cfg(), api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok(150000)),
                         git_info_fn=lambda r: {})
        self.assertIs(report["cost_report"]["within_cap"], True)
        self.assertIs(report["input_headroom"]["passed"], False)

    def test_m2_dry_runs_and_reservations_gain_no_new_keys(self):
        report = dry_run(self.cfg, api_key=FAKE_KEY, connection_factory=FakeFactory(count_ok()), git_info_fn=lambda r: {})
        self.assertNotIn("request_body_sha256_matches_expected", report)
        self.assertNotIn("input_headroom", report)
        a, b = load_cards()
        os.unlink(os.path.join(self.root, report["report_file"]))
        run(self.cfg, **self.run_kwargs(FakeFactory(count_ok(), gen_ok(no_fusion_text(a, b)))))
        self.assertNotIn("input_headroom", self.read_json("M2_RESERVATION.json"))
        self.assertNotIn("request_body_sha256_matches_expected", self.read_json("M2_RUN_RECORD.json"))


class RequestBodyPin(M3TestCase):
    def test_a_one_byte_different_body_stops_before_the_token_count(self):
        for label, cfg in (("body", dataclasses.replace(self.m3, max_tokens=self.m3.max_tokens - 1)),
                           ("pin", dataclasses.replace(self.m3, expected_request_body_sha256=other_hex_digit(M3_REQUEST_BODY_SHA256)))):
            factory = FakeFactory(count_ok(), gen_ok())
            with self.subTest(label), self.assertRaises(HarnessStop) as ctx:
                run(cfg, **self.run_kwargs(factory))
            self.assertIn("request_body_sha256", str(ctx.exception))
            self.assertEqual((factory.connect_attempts, factory.created, factory.requests), (0, 0, []))
            self.assertEqual(self.files(), [])

    def test_the_committed_pin_is_the_hash_of_the_request_the_unmodified_builder_produces(self):
        self.assertEqual(COMMITTED_M3_CONFIG.expected_request_body_sha256, M3_REQUEST_BODY_SHA256)
        bundle = m2_harness._prepare(COMMITTED_M3_CONFIG, M3_PAIR, Path(REPO_ROOT))[1]
        self.assertEqual((bundle.generation_sha256, len(bundle.generation_bytes)), (M3_REQUEST_BODY_SHA256, M3_REQUEST_BODY_BYTES))


class TransportBytes(M3TestCase):
    def test_the_bytes_handed_to_the_transport_are_the_pinned_bytes(self):
        cfg = dataclasses.replace(COMMITTED_M3_CONFIG, evidence_root=self.root, retry_delay_seconds=0.0,
                                  execution_locked=False, generation_locked=False)
        factory = FakeFactory(count_ok(), gen_ok(multiline_no_fusion(*self.cards3)))
        out = run(cfg, **self.run_kwargs(factory))
        self.assertEqual(out["status"], "COMPLETE")
        bundle = m2_harness._prepare(cfg, M3_PAIR, Path(REPO_ROOT))[1]
        generation = factory.generation_requests()
        self.assertEqual(len(generation), 1)
        body = generation[0]["body"]
        self.assertEqual((hashlib.sha256(body).hexdigest(), len(body)), (M3_REQUEST_BODY_SHA256, M3_REQUEST_BODY_BYTES))
        counts = [r for r in factory.requests if r["path"] == cfg.count_tokens_path]
        self.assertEqual(len(counts), 1)
        self.assertEqual(counts[0]["body"], bundle.count_bytes)
        self.assertEqual(self.read_json("M3_RESERVATION.json")["request_body_sha256"], M3_REQUEST_BODY_SHA256)
        self.assertEqual(hashlib.sha256(Path(self.root, "M3_REQUEST_BODY.json").read_bytes()).hexdigest(), M3_REQUEST_BODY_SHA256)
        self.assertEqual(Path(self.root, "M3_REQUEST_BODY.json").read_bytes(), body)

    def test_a_body_altered_by_one_byte_after_hashing_would_be_seen(self):
        """The same assertions, applied to a transport that alters the body, fail: the check is not vacuous."""
        cfg = dataclasses.replace(COMMITTED_M3_CONFIG, evidence_root=self.root, retry_delay_seconds=0.0,
                                  execution_locked=False, generation_locked=False)
        real = m2_harness.send_generation

        def altered(c, body, *a, **kw):
            return real(c, body[:-1] + (b" " if body[-1:] != b" " else b"\n"), *a, **kw)

        factory = FakeFactory(count_ok(), gen_ok(multiline_no_fusion(*self.cards3)))
        with mock.patch.object(m2_harness, "send_generation", altered):
            run(cfg, **self.run_kwargs(factory))
        self.assertNotEqual(hashlib.sha256(factory.generation_requests()[0]["body"]).hexdigest(), M3_REQUEST_BODY_SHA256)


class InputHeadroom(M3TestCase):
    def run_with(self, tokens):
        factory = FakeFactory(count_ok(tokens), gen_ok(multiline_no_fusion(*self.cards3), input_tokens=tokens))
        return factory, run(self.m3, **self.run_kwargs(factory))

    def test_144000_tokens_passes_and_is_recorded(self):
        factory, out = self.run_with(144000)
        self.assertEqual(out["status"], "COMPLETE")
        h = self.read_json("M3_RESERVATION.json")["input_headroom"]
        self.assertEqual((h["passed"], h["factor"], h["counted_input_tokens"], h["cap_usd"]), (True, "1.25", 144000, "2.00"))
        self.assertEqual(Decimal(h["bound_usd"]), Decimal("2"))
        self.assertEqual(len(factory.generation_requests()), 1)

    def test_144001_tokens_stops_after_the_count_and_before_the_reservation(self):
        factory = FakeFactory(count_ok(144001), gen_ok())
        with self.assertRaises(HarnessStop) as ctx:
            run(self.m3, **self.run_kwargs(factory))
        self.assertIn("headroom", str(ctx.exception))
        self.assertEqual((factory.created, factory.paths(), factory.generation_requests()), (1, [self.m3.count_tokens_path], []))
        self.assertNotIn("M3_RESERVATION.json", self.files())
        self.assertEqual(self.files(), [])

    def test_180000_tokens_passes_the_existing_guard_and_fails_headroom(self):
        report = cost_report(180000, self.m3.max_tokens, self.m3.rates, self.m3.spend_cap_usd)
        self.assertIs(report["generation_permitted"], True)
        factory = FakeFactory(count_ok(180000), gen_ok())
        with self.assertRaises(HarnessStop) as ctx:
            run(self.m3, **self.run_kwargs(factory))
        self.assertNotIsInstance(ctx.exception, SpendGuardError)
        self.assertIn("headroom", str(ctx.exception))
        self.assertEqual((factory.generation_requests(), self.files()), ([], []))

    def test_the_headroom_check_precedes_the_reservation_in_the_source(self):
        source = inspect.getsource(run)
        self.assertLess(source.index("_input_headroom("), source.index("store.reserve("))
        self.assertLess(source.index("enforce_spend_guard(report)"), source.index("_input_headroom("))

    def test_a_configuration_without_a_factor_is_unchanged(self):
        factory = FakeFactory(count_ok(180000), gen_ok(multiline_no_fusion(*self.cards3)))
        out = run(dataclasses.replace(self.m3, input_token_headroom_factor=None), **self.run_kwargs(factory))
        self.assertEqual(out["status"], "COMPLETE")
        self.assertNotIn("input_headroom", self.read_json("M3_RESERVATION.json"))


class M3RetryBoundaries(M3TestCase):
    """The D2 condition: the M2-config retry tests are cited unedited; these are their M3 equivalents."""

    def fresh_cfg(self, label):
        root = os.path.join(self.tmp, f"evidence_{label}")
        os.mkdir(root)
        return dataclasses.replace(self.m3, evidence_root=root), root

    def test_the_committed_m3_retry_setting_is_two(self):
        self.assertEqual(COMMITTED_M3_CONFIG.max_retries, 2)
        self.assertEqual(self.m3.max_retries, 2)

    def test_three_connect_failures_exhaust_the_retries_and_block_a_second_invocation(self):
        plans = [{"connect_error": OSError("dns")}, {"connect_error": OSError("refused")}, {"connect_error": OSError("tls")}]
        factory = FakeFactory(count_ok(), *plans)             # a fourth generation connection would raise AssertionError
        out = run(self.m3, **self.run_kwargs(factory))
        self.assertEqual(out["status"], "NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED")
        self.assertEqual(factory.connect_attempts, 1 + 3)
        self.assertEqual(factory.generation_requests(), [])
        self.assertIn("M3_RESERVATION.json", self.files())
        self.assertNotIn("M3_RESPONSE.raw", self.files())
        again = FakeFactory(count_ok(), gen_ok())
        with self.assertRaises(ReservationExists):
            run(self.m3, **self.run_kwargs(again))
        self.assertEqual(again.created, 0)

    def test_one_connect_failure_then_success_sends_exactly_one_generation_request(self):
        factory = ObservingFactory(self.root, count_ok(), {"connect_error": ConnectionResetError("reset")},
                                   gen_ok(multiline_no_fusion(*self.cards3)))
        out = run(self.m3, **self.run_kwargs(factory))
        self.assertEqual(out["status"], "COMPLETE")
        self.assertEqual(len(factory.generation_requests()), 1)
        retry_listing = factory.listings[2]                   # the connection made for the second attempt
        self.assertIn("M3_ATTEMPT_1_OUTCOME.json", retry_listing)
        self.assertIn("M3_ATTEMPT_2_START.json", retry_listing)
        self.assertNotIn("M3_ATTEMPT_2_OUTCOME.json", retry_listing)
        self.assertEqual(self.read_json("M3_ATTEMPT_1_OUTCOME.json")["outcome"], "PRE_TRANSMISSION_FAILURE")

    def test_every_post_transmission_failure_gives_one_generation_request_and_ambiguous(self):
        spare = gen_ok()
        cases = {
            "send raised": {"send_error": ConnectionResetError("reset during send")},
            "no status line": {"getresponse_error": TimeoutError("timed out")},
            "body dropped half way": {"status": 200, "body": b"x" * 400, "read_error_after": ConnectionResetError("dropped")},
            "stream truncated": {"status": 200, "body": gen_ok(truncate=True)["body"]},
            "stream error event": {"status": 200, "body": gen_ok(with_error=True)["body"]},
            "not an event stream": {"status": 200, "body": b"<html>gateway</html>"},
        }
        for label, plan in cases.items():
            cfg, root = self.fresh_cfg(label.replace(" ", "_"))
            factory = FakeFactory(count_ok(), plan, spare, spare)
            with self.subTest(label):
                out = run(cfg, **self.run_kwargs(factory))
                self.assertEqual(out["status"], "AMBIGUOUS")
                self.assertEqual(len(factory.generation_requests()), 1)
                self.assertEqual(factory.created, 2)
                self.assertTrue(os.path.exists(os.path.join(root, "M3_RESERVATION.json")))

    def test_http_errors_give_exactly_one_request_and_http_error(self):
        for status in (400, 429, 500, 529):
            cfg, _ = self.fresh_cfg(str(status))
            factory = FakeFactory(count_ok(), {"status": status, "body": b'{"type":"error"}'}, gen_ok())
            with self.subTest(status):
                out = run(cfg, **self.run_kwargs(factory))
                self.assertEqual(out["status"], "HTTP_ERROR")
                self.assertEqual(len(factory.generation_requests()), 1)
                self.assertEqual(factory.created, 2)

    def test_attempt_logs_precede_every_retry(self):
        plans = [{"connect_error": OSError("dns")}, {"connect_error": OSError("refused")}, gen_ok(multiline_no_fusion(*self.cards3))]
        factory = ObservingFactory(self.root, count_ok(), *plans)
        run(self.m3, **self.run_kwargs(factory))
        # listings[0] is the count connection; listings[1..3] are generation attempts 1..3
        self.assertNotIn("M3_ATTEMPT_1_START.json", factory.listings[0])
        self.assertIn("M3_ATTEMPT_1_START.json", factory.listings[1])
        self.assertIn("M3_ATTEMPT_1_OUTCOME.json", factory.listings[2])
        self.assertIn("M3_ATTEMPT_2_START.json", factory.listings[2])
        self.assertIn("M3_ATTEMPT_2_OUTCOME.json", factory.listings[3])
        self.assertIn("M3_ATTEMPT_3_START.json", factory.listings[3])


class NoOverridesOfTheAuth022Settings(unittest.TestCase):
    def test_no_option_or_environment_variable_reaches_the_new_settings(self):
        for opt in ("--generation-locked", "--unlock-generation", "--generation-lock", "--lock", "--request-body-sha256",
                    "--expected-request-body-sha256", "--headroom", "--headroom-factor", "--input-token-headroom-factor",
                    "--max-retries", "--retries", "--rates-verified-on", "--no-lock"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                m2_harness.main(["run", "--authorization-ref", "T", "--milestone", "m3", opt, "x"])
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                m2_harness.main(["dry-run", "--milestone", "m3", opt, "x"])
        env = {name: "x" for name in ("GENERATION_LOCKED", "M3_GENERATION_LOCKED", "M3_UNLOCK_GENERATION", "REQUEST_BODY_SHA256",
                                      "M3_HEADROOM_FACTOR", "INPUT_TOKEN_HEADROOM_FACTOR", "M3_MAX_RETRIES", "MAX_RETRIES")}
        resolved = SelectionTests().resolved(["dry-run", "--milestone", "m3"], env)
        self.assertIs(resolved, COMMITTED_M3_CONFIG)
        self.assertEqual((resolved.expected_request_body_sha256, resolved.input_token_headroom_factor, resolved.max_retries),
                         (M3_REQUEST_BODY_SHA256, Decimal("1.25"), 2))

    def test_no_function_signature_can_change_the_new_settings(self):
        for fn in (dry_run, run):
            names = " ".join(inspect.signature(fn).parameters)
            for word in ("lock", "headroom", "sha256", "retries", "rates", "pin"):
                self.assertNotIn(word, names)

    def test_the_configuration_is_immutable(self):
        for field in ("generation_locked", "execution_locked", "expected_request_body_sha256", "input_token_headroom_factor", "max_retries"):
            with self.assertRaises(dataclasses.FrozenInstanceError):
                setattr(COMMITTED_M3_CONFIG, field, None)


if __name__ == "__main__":
    unittest.main()
