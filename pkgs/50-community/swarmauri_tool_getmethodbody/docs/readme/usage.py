from swarmauri_tool_getmethodbody import GetMethodBodyTool

source = """class Reader:
    async def read(self):
        # Keep the input intact.
        return await fetch()
"""
result = GetMethodBodyTool().call(source, "Reader.read")
if "error" in result:
    print(result["error"])
else:
    print(result["start_line"], result["end_line"])
    print(result["body"])
