from importlib.metadata import distribution

from swarmauri_schemaconverter_groq import GroqSchemaConverter

entries = distribution("swarmauri_schemaconverter_groq").entry_points
entry = next(item for item in entries if item.name == "GroqSchemaConverter")
assert entry.load() is GroqSchemaConverter
