from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_tooldependency import ToolDependencyGuardrail

policy = ToolDependencyGuardrail(requires={"submit": ["read"]})

context = GuardrailContext(
    "tool.execute",
    metadata={"completed_tools": ["read"], "tool_name": "submit"},
)
assert policy.evaluate(context).allowed
