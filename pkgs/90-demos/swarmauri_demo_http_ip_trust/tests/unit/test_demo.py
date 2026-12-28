import subprocess
import sys
import json


def test_command():
    text = subprocess.check_output(
        [sys.executable, "-I", "-m", "swarmauri_demo_http_ip_trust"],
        text=True,
        timeout=60,
    )
    result = json.loads(text)
    assert result["status_code"] == 200
    assert result["cert_preflight_valid"]
    assert "127.0.0.1" in result["ip_subject_alt_names"]
    assert result["response_jws_verified"]
    assert not result["server_thread_alive_after_shutdown"]
