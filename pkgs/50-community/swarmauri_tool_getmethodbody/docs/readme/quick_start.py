from swarmauri_tool_getmethodbody import GetMethodBodyTool

source = "def add(x, y): return x + y"
result = GetMethodBodyTool()(source, "add")
print(result["body"])
