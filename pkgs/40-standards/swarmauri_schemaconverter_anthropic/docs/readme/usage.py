from importlib.metadata import distribution

from swarmauri_schemaconverter_anthropic import AnthropicSchemaConverter

entries = distribution("swarmauri_schemaconverter_anthropic").entry_points
entry = next(
    item for item in entries if item.name == "AnthropicSchemaConverter"
)
assert entry.load() is AnthropicSchemaConverter
