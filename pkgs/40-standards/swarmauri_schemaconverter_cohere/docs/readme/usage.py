from importlib.metadata import distribution

from swarmauri_schemaconverter_cohere import CohereSchemaConverter

entries = distribution("swarmauri_schemaconverter_cohere").entry_points
entry = next(item for item in entries if item.name == "CohereSchemaConverter")
assert entry.load() is CohereSchemaConverter
