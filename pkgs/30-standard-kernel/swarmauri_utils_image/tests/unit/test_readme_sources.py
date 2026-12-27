import runpy
from importlib.metadata import version
from pathlib import Path


def test_examples():
    assert version("swarmauri_utils_image")
    for example in ("quick_start", "usage"):
        runpy.run_path(
            str(Path(__file__).parents[2] / f"docs/readme/{example}.py")
        )
