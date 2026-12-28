"""Check maintained source files without certifying runtime behavior."""

import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.unit
def test_readme_example_sources():
    root = Path(__file__).resolve().parents[2]
    for relative in ("docs/readme/quick_start.py", "docs/readme/usage.py"):
        source = root / relative
        assert source.is_file() and source.read_text("utf-8").strip()
        if source.suffix == ".py":
            compile(source.read_text("utf-8"), str(source), "exec")


@pytest.mark.unit
def test_readme_verifier_accepts_original_and_rejects_tampering(tmp_path):
    examples = Path(__file__).resolve().parents[2] / "docs" / "readme"
    quick_start = subprocess.run(
        [sys.executable, str(examples / "quick_start.py")],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert quick_start.stdout.strip() == (
        "Wrote payload.bin, payload.jws, and public.key"
    )
    verify = [
        sys.executable,
        str(examples / "usage.py"),
        "payload.bin",
        "payload.jws",
        "public.key",
    ]
    original = subprocess.run(
        verify, cwd=tmp_path, capture_output=True, text=True
    )
    assert (original.returncode, original.stdout.strip()) == (0, "True")
    (tmp_path / "payload.bin").write_bytes(b"changed payload")
    changed = subprocess.run(
        verify, cwd=tmp_path, capture_output=True, text=True
    )
    assert (changed.returncode, changed.stdout.strip()) == (1, "False")
