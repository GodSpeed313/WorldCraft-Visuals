"""AUTH-022 (B-03): tests of proposer.m3_env_check. Synthetic modules for the pure checks, one real subprocess."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from proposer import m3_env_check
from proposer.m3_env_check import SOURCE_LOADERS, check_flags, check_modules, collect_modules

GOOD_FLAGS = {"ignore_environment": True, "no_user_site": True, "no_site": True}
LOADER = SOURCE_LOADERS[0]


class PureChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="envcheck_"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.repo = os.path.join(self.tmp, "repo")
        self.prefix = os.path.join(self.tmp, "prefix")
        self.outside = os.path.join(self.tmp, "elsewhere")
        for d in (self.repo, self.prefix, self.outside):
            os.mkdir(d)

    def module(self, **over):
        m = {"name": "proposer.thing", "is_stdlib": False, "file": os.path.join(self.repo, "proposer", "thing.py"),
             "cached": os.path.join(self.prefix, "repo", "proposer", "thing.cpython-312.pyc"), "loader": LOADER}
        m.update(over)
        return m

    def test_a_clean_source_module_passes(self):
        self.assertEqual(check_modules([self.module()], self.prefix, self.repo), [])
        self.assertEqual(check_flags(GOOD_FLAGS, self.prefix, self.repo), [])

    def test_a_module_with_no_cached_path_passes(self):
        self.assertEqual(check_modules([self.module(cached=None)], self.prefix, self.repo), [])

    def test_a_standard_library_module_outside_the_repository_passes(self):
        std = {"name": "json", "is_stdlib": True, "file": os.path.join(self.outside, "json", "__init__.py"),
               "cached": os.path.join(self.prefix, "json.pyc"), "loader": LOADER}
        builtin = {"name": "sys", "is_stdlib": True, "file": None, "cached": None, "loader": "_frozen_importlib.BuiltinImporter"}
        self.assertEqual(check_modules([std, builtin], self.prefix, self.repo), [])

    def test_a_sourceless_pyc_fails(self):
        pyc = self.module(file=os.path.join(self.repo, "proposer", "thing.pyc"), cached=None,
                          loader="_frozen_importlib_external.SourcelessFileLoader")
        problems = check_modules([pyc], self.prefix, self.repo)
        self.assertTrue(any("not a .py source file" in p for p in problems), problems)
        self.assertTrue(any("not a source loader" in p for p in problems), problems)

    def test_a_sourceless_loader_on_a_py_path_fails(self):
        m = self.module(loader="_frozen_importlib_external.SourcelessFileLoader")
        self.assertTrue(any("not a source loader" in p for p in check_modules([m], self.prefix, self.repo)))

    def test_a_module_outside_the_repository_fails(self):
        m = self.module(file=os.path.join(self.outside, "thing.py"))
        self.assertTrue(any("outside the repository" in p for p in check_modules([m], self.prefix, self.repo)))

    def test_a_module_with_no_file_fails(self):
        m = self.module(file=None, cached=None, loader=None)
        self.assertTrue(check_modules([m], self.prefix, self.repo))

    def test_a_cached_path_outside_the_prefix_fails(self):
        for cached in (os.path.join(self.repo, "proposer", "__pycache__", "thing.cpython-312.pyc"),
                       os.path.join(self.outside, "thing.pyc")):
            with self.subTest(cached=cached):
                problems = check_modules([self.module(cached=cached)], self.prefix, self.repo)
                self.assertTrue(any("not under the pycache prefix" in p for p in problems), problems)

    def test_a_cached_path_is_refused_when_there_is_no_prefix(self):
        self.assertTrue(check_modules([self.module()], None, self.repo))

    def test_a_standard_library_name_loaded_from_inside_the_repository_fails(self):
        shadow = {"name": "json", "is_stdlib": True, "file": os.path.join(self.repo, "json.py"), "cached": None, "loader": LOADER}
        self.assertTrue(any("standard-library name" in p for p in check_modules([shadow], self.prefix, self.repo)))

    def test_startup_customization_modules_fail(self):
        for name in ("site", "sitecustomize", "usercustomize"):
            m = {"name": name, "is_stdlib": name == "site", "file": os.path.join(self.outside, f"{name}.py"), "cached": None, "loader": LOADER}
            with self.subTest(name=name):
                self.assertTrue(check_modules([m], self.prefix, self.repo))

    def test_each_missing_flag_fails(self):
        for flag in GOOD_FLAGS:
            with self.subTest(flag=flag):
                problems = check_flags(dict(GOOD_FLAGS, **{flag: False}), self.prefix, self.repo)
                self.assertTrue(any(flag in p for p in problems), problems)

    def test_a_missing_or_unsuitable_prefix_fails(self):
        self.assertTrue(check_flags(GOOD_FLAGS, None, self.repo))
        self.assertTrue(check_flags(GOOD_FLAGS, os.path.join(self.tmp, "does-not-exist"), self.repo))
        inside = os.path.join(self.repo, "cache")
        os.mkdir(inside)
        self.assertTrue(any("inside the repository" in p for p in check_flags(GOOD_FLAGS, inside, self.repo)))

    def test_collect_modules_describes_the_running_interpreter(self):
        described = {m["name"]: m for m in collect_modules(dict(sys.modules))}
        self.assertTrue(described["json"]["is_stdlib"])
        self.assertFalse(described["proposer.m3_env_check"]["is_stdlib"])
        self.assertEqual(Path(described["proposer.m3_env_check"]["file"]).resolve(), Path(m3_env_check.__file__).resolve())


class RealInterpreter(unittest.TestCase):
    def test_the_check_exits_0_under_the_isolated_invocation(self):
        tmp = os.path.realpath(tempfile.mkdtemp(prefix="envcheck_prefix_"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        prefix = os.path.join(tmp, "pycache")
        os.mkdir(prefix)
        proc = subprocess.run([sys.executable, "-E", "-s", "-S", "-X", f"pycache_prefix={prefix}", "-m", "proposer.m3_env_check"],
                              cwd=str(m3_env_check.REPO_ROOT), capture_output=True, text=True, timeout=120)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        report = json.loads(proc.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(report["problems"], [])
        self.assertEqual(os.path.normcase(os.path.realpath(report["pycache_prefix"])), os.path.normcase(os.path.realpath(prefix)))

    def test_the_check_fails_without_the_isolation_flags(self):
        tmp = os.path.realpath(tempfile.mkdtemp(prefix="envcheck_plain_"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        proc = subprocess.run([sys.executable, "-B", "-m", "proposer.m3_env_check"], cwd=str(m3_env_check.REPO_ROOT),
                              capture_output=True, text=True, timeout=120)
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        self.assertFalse(json.loads(proc.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
