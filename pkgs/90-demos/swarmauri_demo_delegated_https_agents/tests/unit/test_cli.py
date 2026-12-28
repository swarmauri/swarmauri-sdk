import os
import subprocess
import sys

import pytest


@pytest.mark.parametrize(
    ("args", "code", "message"),
    [(["--help"], 0, "LLAMA_SERVER"), ([], 2, "Set QWEN_GGUF")],
)
def test_installed_module(tmp_path, args, code, message):
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-m",
            "swarmauri_delegated_https_agents_demo",
            *args,
        ],
        env={**os.environ, "QWEN_GGUF": str(tmp_path / "missing.gguf")},
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=90,
    )
    assert result.returncode == code, result.stderr
    assert message in result.stdout + result.stderr
