from importlib.metadata import distribution

from swarmauri_schemaconverter_openai import OpenAISchemaConverter

entries = distribution("swarmauri_schemaconverter_openai").entry_points
entry = next(item for item in entries if item.name == "OpenAISchemaConverter")
assert entry.load() is OpenAISchemaConverter
