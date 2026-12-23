from importlib.metadata import distribution

from swarmauri_tool_gunningfog import GunningFogTool

entries = distribution("swarmauri_tool_gunningfog").entry_points
entry = next(item for item in entries if item.name == "GunningFogTool")
assert entry.load() is GunningFogTool
