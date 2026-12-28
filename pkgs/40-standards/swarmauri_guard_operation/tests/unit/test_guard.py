from swarmauri_base.model_providers.ProviderEndpointBase import (
    ProviderEndpointBase,
)
from swarmauri_base.model_providers.ProviderAuthBase import ProviderAuthBase
from swarmauri_base.model_providers.ProviderErrorMapperBase import (
    ProviderErrorMapperBase,
)
from swarmauri_base.model_providers.ModelCatalogBase import ModelCatalogBase
import pytest
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_operation import OperationGuard


class ReadOnly(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "read")


guard = OperationGuard(bindings={"read": [ReadOnly()]})


@pytest.mark.unit
@pytest.mark.asyncio
async def test_decisions():
    assert guard.resource == "Guard"
    assert await guard.aevaluate(GuardrailContext("read"))
    with pytest.raises(GuardrailDenied):
        await guard.aenforce(GuardrailContext("write"))
    with pytest.raises(GuardrailDenied):
        guard.enforce(GuardrailContext("write"))


@pytest.mark.unit
def test_target_contexts_and_unknown_operations():
    from swarmauri_base.agents.AgentBase import AgentBase
    from swarmauri_base.model_providers.ModelProviderBase import (
        ModelProviderBase,
    )
    from swarmauri_base.tools.ToolBase import ToolBase
    from swarmauri_core.guardrails import (
        IAgentGuardrailContext,
        IModelProviderGuardrailContext,
        IToolGuardrailContext,
    )

    seen = []

    class Reject(IGuardrail):
        def evaluate(self, context):
            seen.append(context)
            return GuardrailResult(False)

    class Agent(AgentBase):
        def exec(self, text):
            pytest.fail("agent ran")

    class Tool(ToolBase):
        def __call__(self, text):
            pytest.fail("tool ran")

    policy = OperationGuard(
        bindings={
            key: [Reject()]
            for key in (
                "agent.exec",
                "tool.execute",
                "provider.prepare_connection",
            )
        }
    )
    agent = Agent.model_construct(guard=policy)
    tool = Tool(name="lookup", guard=policy)
    provider = ModelProviderBase(
        auth=ProviderAuthBase(),
        catalog=ModelCatalogBase(),
        error_mapper=ProviderErrorMapperBase(),
        endpoints=ProviderEndpointBase(),
        provider_name="local",
        guard=policy,
    )
    for method in (agent.exec, tool, provider.prepare_connection):
        with pytest.raises(GuardrailDenied):
            method("sample")
    assert isinstance(seen[0], IAgentGuardrailContext)
    assert isinstance(seen[1], IToolGuardrailContext)
    assert seen[1].input == {"text": "sample"}
    assert seen[1].tool_name == "lookup"
    assert isinstance(seen[2], IModelProviderGuardrailContext)
    assert seen[2].provider_name == "local"
    assert not policy.evaluate(GuardrailContext("unknown"))
    assert len(seen) == 3
