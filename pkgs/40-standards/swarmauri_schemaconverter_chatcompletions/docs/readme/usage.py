from types import SimpleNamespace
from swarmauri_schemaconverter_chatcompletions import (
    ChatCompletionsSchemaConverter,
)

tool = SimpleNamespace(
    name="lookup", description="Find a record", input_schema={"type": "object"}
)
assert (
    ChatCompletionsSchemaConverter().convert(tool)["function"]["name"]
    == "lookup"
)
