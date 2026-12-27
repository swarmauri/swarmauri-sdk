import runpy
from importlib import import_module
from importlib.metadata import distribution
from importlib.metadata import version
from pathlib import Path


def test_examples():
    assert version("swarmauri_tool_automatedreadabilityindex")
    for example in ("quick_start", "usage"):
        runpy.run_path(
            str(Path(__file__).parents[2] / f"docs/readme/{example}.py")
        )


def test_all_entry_points_belong_to_this_distribution():
    name = "swarmauri_tool_automatedreadabilityindex"
    package = import_module(name)
    entries = distribution(name).entry_points
    assert set(package.__all__) == {entry.name for entry in entries}
    for entry in entries:
        component = entry.load()
        assert component is getattr(package, entry.name)
        assert component.__module__ == f"{name}.{entry.name}"
