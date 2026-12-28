from swarmauri_message_function import FunctionMessage

item = FunctionMessage(content="ok", name="lookup", tool_call_id="call-1")
assert item.type == "FunctionMessage"
