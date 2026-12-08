"""
AUTH-022 interpreter and bytecode control for IMP-001 M3 (the B-03 control). Standard library only.

    python -E -s -S -X "pycache_prefix=<fresh empty folder>" -m proposer.m3_env_check

Run by the operator before Gate B and Gate C. It is never imported by the harness and it does not authorize
anything: it makes no network call and writes nothing, apart from what Python itself writes into the prefix
folder while compiling source.

It imports `proposer.m2_harness`, then checks that
  * `-E`, `-s` and `-S` are in force and `sys.pycache_prefix` names an existing folder outside the repository;
  * every loaded module that is not part of the standard library is a `.py` source file inside the repository,
    loaded by a source loader (never a sourceless `.pyc`), with any `__cached__` path under the prefix;
  * no loaded module with a standard-library name was taken from inside the repository (a shadow);
  * `site`, `sitecustomize` and `usercustomize` were not loaded.
It prints a JSON report and exits 0 only if every check passed, 1 otherwise.

The decision logic is in `check_flags` and `check_modules`, which are pure: they take plain data, so tests can
feed them synthetic modules.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SOURCE_LOADERS = ("_frozen_importlib_external.SourceFileLoader", "importlib._bootstrap_external.SourceFileLoader")
FORBIDDEN_STARTUP_MODULES = ("site", "sitecustomize", "usercustomize")


def _norm(path) -> str:
    return os.path.normcase(os.path.realpath(str(path)))


def _inside(path, root) -> bool:
    """True when `path` is `root` or lies beneath it. Case-insensitive on Windows; symbolic links are resolved."""
    a, r = _norm(path), _norm(root)
    try:
        return os.path.commonpath([a, r]) == r
    except ValueError:                                              # different drives
        return False


def check_flags(flags: dict, prefix, repo_root) -> list:
    """Problems with the interpreter flags and the bytecode-cache prefix. An empty list means they passed."""
    problems = []
    for name, option in (("ignore_environment", "-E"), ("no_user_site", "-s"), ("no_site", "-S")):
        if not flags.get(name):
            problems.append(f"interpreter flag {option} ({name}) is not set")
    if not prefix:
        problems.append("sys.pycache_prefix is not set (-X pycache_prefix=<fresh empty folder>)")
    else:
        if not os.path.isdir(prefix):
            problems.append(f"pycache prefix {prefix!r} is not an existing folder")
        if _inside(prefix, repo_root):
            problems.append(f"pycache prefix {prefix!r} lies inside the repository")
    return problems


def check_modules(modules: list, prefix, repo_root) -> list:
    """Problems with the loaded modules.

    Each entry is a dict with `name`, `is_stdlib`, `file`, `cached` and `loader` (the loader's `module.ClassName`).
    """
    problems = []
    for m in modules:
        name, file, cached = m.get("name"), m.get("file"), m.get("cached")
        if name in FORBIDDEN_STARTUP_MODULES:
            problems.append(f"{name}: a startup-customization module was loaded")
            continue
        if m.get("is_stdlib"):
            if file and _inside(file, repo_root):
                problems.append(f"{name}: carries a standard-library name but was loaded from inside the repository ({file})")
            continue
        if not file:
            problems.append(f"{name}: not standard library and has no source file")
            continue
        if not str(file).endswith(".py"):
            problems.append(f"{name}: {file} is not a .py source file")
        if not _inside(file, repo_root):
            problems.append(f"{name}: {file} lies outside the repository")
        if m.get("loader") not in SOURCE_LOADERS:
            problems.append(f"{name}: loaded by {m.get('loader')!r}, not a source loader")
        if cached and (not prefix or not _inside(cached, prefix)):
            problems.append(f"{name}: cached path {cached} is not under the pycache prefix")
    return problems


def collect_modules(loaded: dict) -> list:
    """Describe every entry of `sys.modules` as plain data, sorted by name."""
    stdlib = set(getattr(sys, "stdlib_module_names", ())) | set(sys.builtin_module_names)
    out = []
    for name, module in loaded.items():
        loader = getattr(module, "__loader__", None)
        out.append({
            "name": name,
            "is_stdlib": name.split(".")[0] in stdlib,
            "file": getattr(module, "__file__", None),
            "cached": getattr(module, "__cached__", None),
            "loader": None if loader is None else f"{type(loader).__module__}.{type(loader).__name__}",
        })
    return sorted(out, key=lambda m: m["name"])


def main() -> int:
    import proposer.m2_harness  # noqa: F401  # the module set that Gates B and C will run

    flags = {"ignore_environment": bool(sys.flags.ignore_environment), "no_user_site": bool(sys.flags.no_user_site),
             "no_site": bool(sys.flags.no_site)}
    prefix = sys.pycache_prefix
    modules = collect_modules(dict(sys.modules))
    problems = check_flags(flags, prefix, REPO_ROOT) + check_modules(modules, prefix, REPO_ROOT)
    report = {
        "python_version": sys.version, "executable": sys.executable, "repository": str(REPO_ROOT),
        "flags": flags, "pycache_prefix": prefix,
        "stdlib_module_count": sum(1 for m in modules if m["is_stdlib"]),
        "modules": [{k: m[k] for k in ("name", "file", "cached", "loader")} for m in modules if not m["is_stdlib"]],
        "problems": problems, "ok": not problems,
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
