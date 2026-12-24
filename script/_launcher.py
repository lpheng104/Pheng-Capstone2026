"""Run checkout commands with the interpreter created by script/setup."""

from pathlib import Path
import subprocess
import sys


def launch(script_name, *args):
    script_dir = Path(__file__).resolve().parent
    relative_python = "Scripts/python.exe" if sys.platform == "win32" else "bin/python"
    python = script_dir.parent / ".venv" / relative_python
    try:
        return subprocess.call([str(python), str(script_dir / script_name), *args])
    except FileNotFoundError:
        print("Checkout Python was not found. Run python script/setup from the repository root.", file=sys.stderr)
        return 1
