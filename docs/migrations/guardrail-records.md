# Migrating guardrail policies

Install `swarmauri_base` 0.12 and import from `swarmauri_base.guardrails` wherever code constructs a context or a result. Policies can accept any implementation of the corresponding `swarmauri_core.guardrails` contract. The old concrete core imports are removed.

```python
from swarmauri_core.guardrails import IGuardrail, IGuardrailContext, IGuardrailResult
from swarmauri_base.guardrails import GuardrailResult, ToolGuardrailContext


class ReadOnly(IGuardrail):
    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        return GuardrailResult(context.operation == "read")


request = ToolGuardrailContext("read", tool_name="lookup")
assert ReadOnly().evaluate(request)
checked = request.revised(output="found")
assert ToolGuardrailContext(**checked.to_payload()) == checked
```

Use `IGuardrailContext` for the common contract. For operation-specific checks, use `IAgentGuardrailContext`, `IToolGuardrailContext`, `IModelGuardrailContext`, `IModelProviderGuardrailContext`, `IPipelineGuardrailContext`, or `IWorkflowGuardrailContext`. Each extends the common contract. SDK hosts can prepare contexts using layer 20 bases, so checking against a particular concrete leaf can reject a valid context.

Pass specialized fields by keyword. The agent, tool and model contexts project authoritative values into policy metadata. Use `revised()` for validated copies and `to_payload()` for domain fields. The mapping excludes component metadata. Inputs and outputs can still contain application objects that need their own serialization.

Custom guards implementing `IGuard` directly must implement both asynchronous methods. Inherit `GuardBase` to reuse its synchronous delegation for `aevaluate` and `aenforce`. Evaluation remains advisory. Enforce before dispatch to apply quota claims.
