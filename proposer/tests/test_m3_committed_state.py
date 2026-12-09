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
        # (i) the committed values after the AUTH-022 closure (C.6): both locks restored
        self.assertIs(c.execution_locked, True)
        self.assertIs(c.generation_locked, True)
        self.assertEqual(c.max_retries, 2)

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

        # (iii) dry_run() on the committed configuration, with and without a key, stops on the execution lock and touches nothing
        for key in (FAKE_KEY, ""):
            factory = FakeFactory(count_ok())
            with mock.patch.object(m2_harness, "verify_root") as verify, mock.patch.object(m2_harness, "_store") as store:
                with self.assertRaises(HarnessStop) as ctx:
                    dry_run(dataclasses.replace(c, evidence_root=self.root), api_key=key, connection_factory=factory,
                            git_info_fn=lambda r: {})
            self.assertIn("execution-locked", str(ctx.exception))
            self.assertEqual((factory.connect_attempts, factory.created, factory.requests), (0, 0, []))
            verify.assert_not_called()
            store.assert_not_called()

        # (iv) through the CLI, with no API key, both commands exit 2 with a message naming a lock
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
        self.assertIn("execution-locked", err)
