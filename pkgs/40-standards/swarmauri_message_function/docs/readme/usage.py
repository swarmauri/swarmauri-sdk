from swarmauri_message_function import FunctionMessage

item = FunctionMessage(content="ok", name="lookup", tool_call_id="call-1")
assert item.type == "FunctionMessage"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
