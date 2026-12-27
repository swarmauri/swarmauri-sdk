from importlib.metadata import distribution

from swarmauri_tool_automatedreadabilityindex import (
    AutomatedReadabilityIndexTool,
)

entries = distribution("swarmauri_tool_automatedreadabilityindex").entry_points
entry = next(
    item for item in entries if item.name == "AutomatedReadabilityIndexTool"
)
assert entry.load() is AutomatedReadabilityIndexTool
