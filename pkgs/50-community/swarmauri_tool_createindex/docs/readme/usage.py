from swarmauri_tool_createindex import CreateIndexTool

sources = {
    "old.py": "limit = 10",
    "new.py": "limit: int = 20",
    "draft.py": "def work(",
}
result = CreateIndexTool().call(sources)
for declaration in result["index"]["limit"]:
    print(declaration["file"], declaration["line"])
print(sorted(result["errors"]))
