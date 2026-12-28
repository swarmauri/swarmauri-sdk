import subprocess
import sys


def test_command():
    text = subprocess.check_output(
        [sys.executable, "-I", "-m", "swarmauri_demo_attenuating_delegation"],
        text=True,
        timeout=60,
    )
    assert text.count("ALLOW") == 2
    assert text.count("DENY") == 5
    assert "after root revocation" in text
