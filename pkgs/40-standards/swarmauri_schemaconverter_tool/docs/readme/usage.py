from types import SimpleNamespace
from swarmauri_schemaconverter_tool import ToolSchemaConverter

tool = SimpleNamespace(
    name="lookup", description="Look up a record", parameters=[]
)
assert ToolSchemaConverter().convert(tool)["parameters"]["properties"] == {}
