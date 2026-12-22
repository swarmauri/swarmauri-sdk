from swarmauri_tool_getrelevantcode import GetRelevantCodeTool

sources = {
    "writer.py": "class Writer:\n    def save(self): ...",
    "worker.py": "def flush():\n    writer.save()",
}
result = GetRelevantCodeTool().call(sources, "writer.save", context_lines=1)
for hit in result["matches"]:
    print(hit["file"], hit["line"], hit["kind"])
    print(hit["snippet"])
