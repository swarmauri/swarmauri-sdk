import importlib

import pytest


@pytest.mark.parametrize(
    "name",
    [
        "agents",
        "stt",
        "tts",
        "llms",
        "tool_llms",
        "vlms",
        "tracing",
        "schema_converters",
    ],
)
def test_removed_namespace(name):
    with pytest.warns(DeprecationWarning, match="standard-components.md"):
        with pytest.raises(ModuleNotFoundError, match="standalone"):
            importlib.import_module(f"swarmauri_standard.{name}")


@pytest.mark.parametrize(
    "name",
    [
        "tools.AutomatedReadabilityIndexTool",
        "tools.ColemanLiauIndexTool",
        "tools.FleschKincaidTool",
        "tools.FleschReadingEaseTool",
        "tools.GunningFogTool",
        "toolkits.AccessibilityToolkit",
    ],
)
def test_removed_readability(name):
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module(f"swarmauri_standard.{name}")

    family, _, component = name.partition(".")
    package = importlib.import_module(f"swarmauri_standard.{family}")
    with pytest.warns(DeprecationWarning, match="standard-components.md"):
        with pytest.raises(ModuleNotFoundError, match="swarmauri_tool"):
            getattr(package, component)
