from pathlib import Path
from runpy import run_path


def test_example():
    run_path(str(Path(__file__).with_name("quick_start.py")))


def test_usage():
    run_path(str(Path(__file__).with_name("usage.py")))
