from swarmauri_toolexecutor_default import ToolExecutor

item = ToolExecutor()
assert callable(item.execute) and callable(item.aexecute)
payload = item.model_dump_json()
restored = ToolExecutor.model_validate_json(payload)
assert restored.model_dump() == item.model_dump()
