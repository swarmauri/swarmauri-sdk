import os

from swarmauri_tool_contextdevsearch import ContextDevSearchTool

tool = ContextDevSearchTool(api_key=os.environ["CONTEXT_DEV_API_KEY"])
print(tool.call(query="Python context manager documentation", limit=3))
