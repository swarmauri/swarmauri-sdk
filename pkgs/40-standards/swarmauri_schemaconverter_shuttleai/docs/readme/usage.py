from importlib.metadata import distribution

from swarmauri_schemaconverter_shuttleai import ShuttleAISchemaConverter

entries = distribution("swarmauri_schemaconverter_shuttleai").entry_points
entry = next(
    item for item in entries if item.name == "ShuttleAISchemaConverter"
)
assert entry.load() is ShuttleAISchemaConverter
