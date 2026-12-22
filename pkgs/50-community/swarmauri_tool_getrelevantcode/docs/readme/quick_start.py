from swarmauri_tool_getrelevantcode import GetRelevantCodeTool

sources = {"job.py": "def job():\n    store.save(item)"}
result = GetRelevantCodeTool()(sources, "save")
print(result["matches"][0]["scope"])
