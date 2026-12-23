from importlib.metadata import distribution

from swarmauri_toolkit_accessibility import AccessibilityToolkit

entries = distribution("swarmauri_toolkit_accessibility").entry_points
entry = next(item for item in entries if item.name == "AccessibilityToolkit")
assert entry.load() is AccessibilityToolkit
