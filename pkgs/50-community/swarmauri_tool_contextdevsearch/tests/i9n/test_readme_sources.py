"""Check maintained example syntax; native TLS tests cover runtime behavior."""

from pathlib import Path
import pytest


@pytest.mark.i9n
def test_readme_sources():
    root = Path(__file__).resolve().parents[2]
    for name in ("quick_start", "usage"):
        path = root / "docs" / "readme" / (name + ".py")
        compile(path.read_text(), str(path), "exec")
