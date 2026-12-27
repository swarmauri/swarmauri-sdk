from importlib.metadata import distribution

from swarmauri_schemaconverter_mistral import MistralSchemaConverter

entries = distribution("swarmauri_schemaconverter_mistral").entry_points
entry = next(item for item in entries if item.name == "MistralSchemaConverter")
assert entry.load() is MistralSchemaConverter
