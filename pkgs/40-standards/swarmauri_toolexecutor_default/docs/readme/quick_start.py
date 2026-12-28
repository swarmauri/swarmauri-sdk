from swarmauri_toolexecutor_default import ToolExecutor

item = ToolExecutor()
assert callable(item.execute) and callable(item.aexecute)
