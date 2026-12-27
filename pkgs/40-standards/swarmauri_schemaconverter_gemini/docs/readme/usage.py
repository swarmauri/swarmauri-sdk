from importlib.metadata import distribution

from swarmauri_schemaconverter_gemini import GeminiSchemaConverter

entries = distribution("swarmauri_schemaconverter_gemini").entry_points
entry = next(item for item in entries if item.name == "GeminiSchemaConverter")
assert entry.load() is GeminiSchemaConverter
