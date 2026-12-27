from importlib.metadata import distribution

from swarmauri_tool_fleschreadingease import FleschReadingEaseTool

entries = distribution("swarmauri_tool_fleschreadingease").entry_points
entry = next(item for item in entries if item.name == "FleschReadingEaseTool")
assert entry.load() is FleschReadingEaseTool
