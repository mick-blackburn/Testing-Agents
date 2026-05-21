"""Run Python compile checks without writing __pycache__ inside the repo."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


DEFAULT_TARGETS = [
    "99-scripts",
    "01-global-test-cases/02-ui-actions",
    "01-global-test-cases/03-validation-engine",
]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile Python files using a temporary pycache prefix"
    )
    parser.add_argument(
        "targets",
        nargs="*",
        default=DEFAULT_TARGETS,
        help="Files or directories to compile",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    cache_dir = Path(tempfile.gettempdir()) / "testing-agents-pycache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    missing = []
    for target in args.targets:
        path = (repo_root / target).resolve()
        if not path.exists():
            missing.append(str(path))
    if missing:
        for path in missing:
            print(f"Missing compile target: {path}", file=sys.stderr)
        return 1

    env = os.environ.copy()
    env["PYTHONPYCACHEPREFIX"] = str(cache_dir)
    command = [sys.executable, "-m", "compileall", "-q", *args.targets]
    completed = subprocess.run(command, cwd=repo_root, env=env, check=False)
    print(f"Used temporary pycache prefix: {cache_dir}")

    # Cleanup is best-effort. A locked temp cache should not mask compile status.
    shutil.rmtree(cache_dir, ignore_errors=True)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
