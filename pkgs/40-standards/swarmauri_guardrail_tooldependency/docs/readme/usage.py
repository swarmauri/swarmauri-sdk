from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_tooldependency import ToolDependencyGuardrail

policy = ToolDependencyGuardrail(requires={"submit": ["read"]})

context = GuardrailContext(
    "tool.execute", metadata={"completed_tools": [], "tool_name": "submit"}
)
assert not policy.evaluate(context).allowed
