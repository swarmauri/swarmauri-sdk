from typing import Any, Literal

from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.guarded_models import IGuardedModel
from swarmauri_core.guardrails import GuardrailContext, IGuardrail
from swarmauri_core.models import IModel

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails import enforce


@ComponentBase.register_model()
class GuardedModelBase(IGuardedModel, ComponentBase):
    """Share model identity and policy enforcement across implementations."""

    model_config = ConfigDict(extra="forbid")
    resource: Literal["GuardedModel"] = Field(
        default=ResourceTypes.GUARDED_MODEL.value, frozen=True
    )
    type: Literal["GuardedModelBase"] = "GuardedModelBase"
    model: IModel = Field(frozen=True, exclude=True, repr=False)
    guardrail: IGuardrail = Field(frozen=True, exclude=True, repr=False)
    output_guardrail: IGuardrail | None = Field(
        default=None, frozen=True, exclude=True, repr=False
    )

    provider: Any = Field(default=None, exclude=True, repr=False)
    capabilities: Any = Field(default=None, exclude=True, repr=False)

    @model_validator(mode="after")
    def _identify(self):
        self.name = self.model.name
        self.provider = self.model.provider
        self.capabilities = self.model.capabilities
        return self

    def _start(self, method, args, kwargs):
        metadata = dict(kwargs.pop("guardrail_metadata", {}) or {})
        metadata["model"] = self.model.name
        payload = (
            args[0]
            if len(args) == 1 and not kwargs
            else {"args": args, "kwargs": kwargs}
        )
        ctx = GuardrailContext(method, input=payload, metadata=metadata)
        enforce(self.guardrail, ctx)
        return ctx, getattr(self.model, method)(*args, **kwargs)

    def _finish(self, ctx, value):
        if self.output_guardrail is not None:
            enforce(
                self.output_guardrail,
                GuardrailContext(
                    ctx.operation,
                    input=ctx.input,
                    output=value,
                    metadata=ctx.metadata,
                ),
            )
        return value
