from swarmauri_standard.records.guardrails import ToolGuardrailContext

request = ToolGuardrailContext(
    "tool.execute",
    tool_name="lookup",
    input={"id": 7},
    metadata={"tool_name": "untrusted"},
)
assert request.metadata["tool_name"] == "lookup"
response = request.revised(output="found")
assert request.output is None
assert ToolGuardrailContext(**response.to_payload()) == response
