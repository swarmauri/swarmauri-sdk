"""Opt-in checks for concrete resource methods, including overrides."""

import inspect
from contextlib import nullcontext
from functools import wraps
from typing import ClassVar

from pydantic import BaseModel, Field, model_validator
from pydantic.json_schema import SkipJsonSchema
from swarmauri_core.guardrails import (
    IGuardrailHost,
    IGuardrail,
    IGuardrailContext,
    IGuardrailResult,
)
from swarmauri_base.guardrails.AgentGuardrailContext import (
    AgentGuardrailContext,
)
from swarmauri_base.guardrails.GuardrailResult import GuardrailResult
from swarmauri_base.guardrails.ModelGuardrailContext import (
    ModelGuardrailContext,
)
from swarmauri_base.guardrails.ModelProviderGuardrailContext import (
    ModelProviderGuardrailContext,
)
from swarmauri_base.guardrails.PipelineGuardrailContext import (
    PipelineGuardrailContext,
)
from swarmauri_base.guardrails.ToolGuardrailContext import (
    ToolGuardrailContext,
)
from swarmauri_base.guardrails.WorkflowGuardrailContext import (
    WorkflowGuardrailContext,
)
from swarmauri_core.guards import IGuard

from .enforcement import enforce_all, evaluate_all, tool_scope


class GuardrailMixin(IGuardrailHost):
    """Share admission and output checks without changing provider APIs."""

    guard: SkipJsonSchema[IGuard | None] = Field(
        default=None, exclude=True, repr=False
    )
    guardrails: SkipJsonSchema[tuple[IGuardrail, ...]] = Field(
        default=(), exclude=True, repr=False
    )
    output_guardrails: SkipJsonSchema[tuple[IGuardrail, ...]] = Field(
        default=(), exclude=True, repr=False
    )
    tool_context_type: ClassVar[type[ToolGuardrailContext]] = (
        ToolGuardrailContext
    )
    _guard_operations: ClassVar[dict[str, str]] = {}

    @model_validator(mode="after")
    def _validate_policy(self):
        if self.guard is not None and self.guardrails:
            raise ValueError("Configure either guard or guardrails")
        return self

    def evaluate_guardrails(
        self, context: IGuardrailContext
    ) -> IGuardrailResult:
        if self.guard is not None:
            return self.guard.evaluate(context)
        if not self.guardrails:
            return GuardrailResult(True)
        return evaluate_all(
            self.guardrails, context, result_factory=GuardrailResult
        )

    def enforce_guardrails(self, context: IGuardrailContext) -> None:
        if self.guard is not None:
            self.guard.enforce(context)
        elif self.guardrails:
            enforce_all(self.guardrails, context)

    async def aevaluate_guardrails(
        self, context: IGuardrailContext
    ) -> IGuardrailResult:
        if self.guard is not None:
            return await self.guard.aevaluate(context)
        return self.evaluate_guardrails(context)

    async def aenforce_guardrails(self, context: IGuardrailContext) -> None:
        if self.guard is not None:
            await self.guard.aenforce(context)
        else:
            self.enforce_guardrails(context)

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if not issubclass(cls, BaseModel):
            cls._install_guard_methods()

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs):
        super().__pydantic_init_subclass__(**kwargs)
        # Pydantic restores inherited class variables after __init_subclass__.
        cls._install_guard_methods()

    @classmethod
    def _install_guard_methods(cls):
        for name, operation in cls._guard_operations.items():
            method = cls.__dict__.get(name)
            if inspect.isfunction(method) and not getattr(
                method, "__isabstractmethod__", False
            ):
                setattr(cls, name, _guard_method(name, operation, method))


def _context(resource, operation, method, args, kwargs):
    if operation == "pipeline.execute":
        return PipelineGuardrailContext(
            operation,
            pipeline_id=str(resource.id),
            task_count=len(resource.tasks),
            parallel=resource.parallel,
            input=[
                {"args": item["args"], "kwargs": item["kwargs"]}
                for item in resource.tasks
            ],
        )
    if operation == "workflow.step":
        snapshot = args[0] if args else kwargs["snapshot"]
        return WorkflowGuardrailContext(
            operation,
            execution_id=snapshot.execution_id,
            driver=snapshot.driver,
            revision=snapshot.revision,
            input=snapshot.state,
        )
    if operation == "tool.execute":
        bound = inspect.signature(method).bind(resource, *args, **kwargs)
        arguments = dict(bound.arguments)
        arguments.pop(next(iter(arguments)), None)
        for key, param in inspect.signature(method).parameters.items():
            if param.kind is inspect.Parameter.VAR_KEYWORD:
                arguments.update(arguments.pop(key, {}))
        return resource.tool_context_type(
            operation, input=arguments, tool_name=resource.name
        )

    if operation == "provider.prepare_connection":
        capability = args[0] if args else kwargs.get("capability")
        model = args[1] if len(args) > 1 else kwargs.get("model")
        return ModelProviderGuardrailContext(
            operation,
            provider_name=resource.provider_name,
            capability=capability,
            model_name=model,
            input={"capability": capability, "model": model},
        )

    metadata = dict(kwargs.pop("guardrail_metadata", {}) or {})
    payload = (
        args[0]
        if len(args) == 1 and not kwargs
        else ({"args": args, "kwargs": kwargs} if args else kwargs)
    )
    if operation.startswith("agent."):
        return AgentGuardrailContext(
            operation, agent_id=resource.id, input=payload, metadata=metadata
        )
    return ModelGuardrailContext(
        operation, model_name=resource.name, input=payload, metadata=metadata
    )


def _guard_method(name, operation, method):
    """Install once per override, skipping duplicate checks on super calls."""

    def prepare(self, args, kwargs):
        if not (
            self.guard is not None or self.guardrails or self.output_guardrails
        ):
            return None
        if getattr(type(self), name) is not wrapped:
            return None
        return _context(self, operation, method, args, kwargs)

    def checked(self, ctx, value):
        if ctx is not None and self.output_guardrails:
            enforce_all(self.output_guardrails, ctx.revised(output=value))
        return value

    def stream_check(self, ctx, text, part):
        if ctx is not None and self.output_guardrails:
            if isinstance(part, str):
                text += part
            checked(self, ctx, text if isinstance(part, str) else part)
        return text

    async def aiterate(self, ctx, source):
        text = ""
        try:
            async for part in source:
                text = stream_check(self, ctx, text, part)
                yield part
        finally:
            if hasattr(source, "aclose"):
                await source.aclose()

    def iterate(self, ctx, source):
        text = ""
        try:
            for part in source:
                text = stream_check(self, ctx, text, part)
                yield part
        finally:
            if hasattr(source, "close"):
                source.close()

    def finish(self, ctx, value):
        if ctx is None or not self.output_guardrails:
            return value
        if name == "stream":
            return iterate(self, ctx, value)
        if name == "astream":
            return aiterate(self, ctx, value)
        return checked(self, ctx, value)

    if inspect.isasyncgenfunction(method):

        @wraps(method)
        async def wrapped(self, *args, **kwargs):
            ctx = prepare(self, args, kwargs)
            if ctx is not None:
                await self.aenforce_guardrails(ctx)
            source = method(self, *args, **kwargs)
            iterator = aiterate(self, ctx, source)
            try:
                async for part in iterator:
                    yield part
            finally:
                await iterator.aclose()
    elif inspect.iscoroutinefunction(method):

        @wraps(method)
        async def wrapped(self, *args, **kwargs):
            with (
                tool_scope() if operation == "tool.execute" else nullcontext()
            ):
                ctx = prepare(self, args, kwargs)
                if ctx is not None:
                    await self.aenforce_guardrails(ctx)
                return finish(self, ctx, await method(self, *args, **kwargs))
    else:

        @wraps(method)
        def wrapped(self, *args, **kwargs):
            with (
                tool_scope() if operation == "tool.execute" else nullcontext()
            ):
                ctx = prepare(self, args, kwargs)
                if ctx is not None:
                    self.enforce_guardrails(ctx)
                return finish(self, ctx, method(self, *args, **kwargs))

    return wrapped
