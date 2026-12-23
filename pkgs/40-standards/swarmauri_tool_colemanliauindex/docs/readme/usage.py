from importlib.metadata import distribution

from swarmauri_tool_colemanliauindex import ColemanLiauIndexTool

entries = distribution("swarmauri_tool_colemanliauindex").entry_points
entry = next(item for item in entries if item.name == "ColemanLiauIndexTool")
assert entry.load() is ColemanLiauIndexTool
