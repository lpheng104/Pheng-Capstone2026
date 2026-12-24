"""Exercise the checkout launchers without running the application or MongoDB."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import venv

import pytest

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "script"
LAUNCHERS = {"start": ["start"], "test": ["test"], "smoke": []}


@pytest.fixture(scope="module")
def checkout(tmp_path_factory):
    root = tmp_path_factory.mktemp("checkout")
    shutil.copytree(SCRIPT_DIR, root / "script")
    return root


def run_launcher(checkout, name):
    return subprocess.run(
        [sys.executable, str(checkout / "script" / name), "--example-flag"],
        cwd=checkout.parent, capture_output=True, text=True, timeout=30,
    )


@pytest.mark.parametrize("launcher", LAUNCHERS)
def test_missing_environment_explains_setup(checkout, launcher):
    result = run_launcher(checkout, launcher)
    assert result.returncode != 0
    assert "python script/setup" in result.stderr
    assert "Traceback" not in result.stderr


@pytest.fixture(scope="module")
def ready_checkout(checkout):
    root = checkout.with_name("configured-checkout")
    shutil.copytree(checkout, root)
    venv.EnvBuilder(with_pip=False).create(root / ".venv")
    downstream = "import json, sys\nprint(json.dumps(sys.argv[1:]))\nraise SystemExit(7)\n"
    for name in ("manage.py", "smoke.py"):
        (root / "script" / name).write_text(downstream, encoding="utf-8")
    return root


@pytest.mark.parametrize("launcher, prefix", LAUNCHERS.items())
def test_existing_environment_forwards_args_and_exit_status(ready_checkout, launcher, prefix):
    result = run_launcher(ready_checkout, launcher)
    assert result.returncode == 7
    assert json.loads(result.stdout) == [*prefix, "--example-flag"]
