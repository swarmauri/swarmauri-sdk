from pathlib import Path
import subprocess
import sys


def test_installed_plugin_examples():
    examples = Path(__file__).parents[2] / "docs" / "readme"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            str(examples / "quick_start.py"),
            str(examples / "usage.py"),
        ],
        check=True,
    )
