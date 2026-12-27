from importlib.metadata import distribution

from swarmauri_agent_tool import ToolAgent

entries = distribution("swarmauri_agent_tool").entry_points
entry = next(item for item in entries if item.name == "ToolAgent")
assert entry.load() is ToolAgent
