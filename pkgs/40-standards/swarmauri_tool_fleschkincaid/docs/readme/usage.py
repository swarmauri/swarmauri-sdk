from importlib.metadata import distribution

from swarmauri_tool_fleschkincaid import FleschKincaidTool

entries = distribution("swarmauri_tool_fleschkincaid").entry_points
entry = next(item for item in entries if item.name == "FleschKincaidTool")
assert entry.load() is FleschKincaidTool
