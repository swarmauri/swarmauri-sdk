from swarmauri_tool_createindex import CreateIndexTool

sources = {"queue.py": "class Queue:\n    def pop(self): ..."}
result = CreateIndexTool()(sources)
print(result["index"]["Queue.pop"][0]["line"])
