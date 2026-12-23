"""Standard tools and the historical subprocess import alias."""

import sys as _sys
from importlib import import_module as _import_module

from .._removed import removed

SubprocessTool = _import_module(".subprocessTool", __name__)
_sys.modules[f"{__name__}.SubprocessTool"] = SubprocessTool


_REPLACEMENTS = {
    "AutomatedReadabilityIndexTool": (
        "swarmauri_tool_automatedreadabilityindex"
    ),
    "ColemanLiauIndexTool": "swarmauri_tool_colemanliauindex",
    "FleschKincaidTool": "swarmauri_tool_fleschkincaid",
    "FleschReadingEaseTool": "swarmauri_tool_fleschreadingease",
    "GunningFogTool": "swarmauri_tool_gunningfog",
}


def __getattr__(name: str):
    if name in _REPLACEMENTS:
        removed(f"{__name__}.{name}", _REPLACEMENTS[name])
    raise AttributeError(name)
