import os

from swarmauri_tool_contextsearch import ContextSearchTool

tool = ContextSearchTool(api_key=os.environ["CONTEXT_DEV_API_KEY"])
print(tool.call(query="Python context manager documentation", limit=3))
