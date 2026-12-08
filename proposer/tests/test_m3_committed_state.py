"""AUTH-022: the only test file that reads the committed IMP-001 M3 lock state.

Every behavior test elsewhere sets both locks explicitly, so a change to the committed locks fails here and
nowhere else. The Gate C PR and the closure PR each replace the one function below with a text fixed in advance
in AUTH-022 (C.1.2 and C.6) and edit nothing else.

Nothing here reads, creates or lists the real evidence folder, and no test can reach the network.
"""

from __future__ import annotations

import contextlib
import dataclasses
import io
import os
from unittest import mock

from proposer import m2_harness
from proposer.m2_config import COMMITTED_M3_CONFIG
from proposer.m2_harness import HarnessStop, dry_run, run
from proposer.tests.m2_support import FAKE_KEY, FakeFactory, M2TestCase, count_ok


class CommittedM3LockState(M2TestCase):
    def test_m3_committed_lock_state(self):
        c = COMMITTED_M3_CONFIG
        # (i) the committed values
        self.assertIs(c.execution_locked, False)
        self.assertIs(c.generation_locked, True)
        self.assertEqual(c.max_retries, 2)
        self.assertEqual(c.rates.verified_on, "2026-12-06")

        # (ii) run() on the committed configuration, with and without a key, stops on the generation lock and touches nothing
        for key in (FAKE_KEY, ""):
            factory = FakeFactory(count_ok())
            with mock.patch.object(m2_harness, "verify_root") as verify, mock.patch.object(m2_harness, "_store") as store:
                with self.assertRaises(HarnessStop) as ctx:
                    run(c, api_key=key, authorization_ref="T", connection_factory=factory, git_info_fn=lambda r: {})
            self.assertIn("generation-locked", str(ctx.exception))
            self.assertEqual((factory.connect_attempts, factory.created, factory.requests), (0, 0, []))
            verify.assert_not_called()
            store.assert_not_called()

        # (iii) dry_run() on the committed configuration, only the evidence root swapped for a temporary one
        factory = FakeFactory(count_ok())
        report = dry_run(dataclasses.replace(c, evidence_root=self.root), api_key=FAKE_KEY, connection_factory=factory,
                         git_info_fn=lambda r: {})
        self.assertEqual(report["status"], "COMPLETE")
        self.assertEqual((factory.created, factory.paths(), factory.generation_requests()),
                         (1, [c.count_tokens_path], []))

        # (iv) through the CLI, with no API key
        def cli(argv):
            err = io.StringIO()
            with mock.patch.dict(os.environ, {}, clear=False) as env:
                env.pop("ANTHROPIC_API_KEY", None)
                with contextlib.redirect_stderr(err), mock.patch.object(m2_harness, "verify_root") as verify:
                    code = m2_harness.main(argv)
                verify.assert_not_called()
            return code, err.getvalue()

        code, err = cli(["run", "--authorization-ref", "T", "--milestone", "m3"])
        self.assertEqual(code, 2)
        self.assertIn("generation-locked", err)
        code, err = cli(["dry-run", "--milestone", "m3"])
        self.assertEqual(code, 2)
        self.assertIn("no API key", err)
