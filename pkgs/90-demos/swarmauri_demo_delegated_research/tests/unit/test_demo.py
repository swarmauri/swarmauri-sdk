import subprocess
import sys
import json


def test_command():
    text = subprocess.check_output(
        [sys.executable, "-I", "-m", "swarmauri_demo_delegated_research"],
        text=True,
        timeout=60,
    )
    report = json.loads(text)
    assert report["execution"]["status"] == "completed"
    assert report["trace"]
