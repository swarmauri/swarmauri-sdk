import os

from swarmauri_tool_contextsearch import ContextSearchTool

tool = ContextSearchTool(api_key=os.environ["CONTEXT_DEV_API_KEY"])
configuration = tool.model_dump()
restored = ContextSearchTool(
    **configuration,
    api_key=os.environ["CONTEXT_DEV_API_KEY"],
    guard=tool.guard,
    guardrails=tool.guardrails,
    output_guardrails=tool.output_guardrails,
)
for result in restored.call(
    query="Python context manager documentation", limit=3
)["results"]:
    print(result["url"], result["highlights"])
