"""Run upstream's offline checks (CONTRIBUTING.md, Checks) as one command for tgma.

Fork-only file: never part of an upstream PR. Exits non-zero if any check fails.
ShellCheck runs when it is on PATH; CI runs it in any case.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
SHELL_SCRIPTS = [
    "plugins/paradox-ai-modding/skills/ck3-modding/scripts/check_compat.sh",
    "tests/test_check_compat.sh",
]

checks = [
    ("unit tests", [PY, "-m", "unittest", "discover", "-s", "tests"]),
    ("markdown links", [PY, "tests/check_links.py"]),
]
bash = shutil.which("bash")
if bash:
    checks.append(("check_compat.sh fixtures", [bash, "tests/test_check_compat.sh"]))
else:
    print("SKIP check_compat.sh fixtures: bash not found")
shellcheck = shutil.which("shellcheck")
if shellcheck:
    checks.append(("shellcheck", [shellcheck, *SHELL_SCRIPTS]))
else:
    print("SKIP shellcheck: not on PATH (CI still runs it)")

failed = []
for name, cmd in checks:
    print(f"== {name}", flush=True)
    if subprocess.run(cmd, cwd=ROOT).returncode != 0:
        failed.append(name)

if failed:
    print("FAILED: " + ", ".join(failed))
    sys.exit(1)
print("all checks passed")
