import subprocess
import sys


def test_command():
    text = subprocess.check_output(
        [sys.executable, "-I", "-m", "swarmauri_demo_supervisor_agent"],
        text=True,
        timeout=60,
    )
    assert text.strip().endswith("completed")
