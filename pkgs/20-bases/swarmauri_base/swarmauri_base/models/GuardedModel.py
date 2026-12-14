"""Explicit model adapter for guarded provider calls."""

import inspect
from typing import Any

from swarmauri_core.guardrails import GuardrailContext, IGuardrail

from swarmauri_base.guardrails import enforce


class GuardedModel:
    """Check model requests and optionally responses before exposing them."""

    def __init__(
        self,
        model: Any,
        guardrail: IGuardrail,
        *,
        output_guardrail: IGuardrail | None = None,
    ):
        self.model = model
        self.guardrail = guardrail
        self.output_guardrail = output_guardrail

    def _start(self, method, args, kwargs):
        metadata = dict(kwargs.pop("guardrail_metadata", {}) or {})
        metadata["model"] = getattr(
            self.model, "name", type(self.model).__name__
        )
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

    def predict(self, *args, **kwargs):
        """Check one synchronous prediction."""
        ctx, value = self._start("predict", args, kwargs)
        return self._finish(ctx, value)

    async def apredict(self, *args, **kwargs):
        """Check one asynchronous prediction."""
        ctx, value = self._start("apredict", args, kwargs)
        return self._finish(ctx, await value)

    def batch(self, *args, **kwargs):
        """Treat one provider batch as a single operation."""
        ctx, value = self._start("batch", args, kwargs)
        return self._finish(ctx, value)

    async def abatch(self, *args, **kwargs):
        """Check an asynchronous batch."""
        ctx, value = self._start("abatch", args, kwargs)
        return self._finish(ctx, await value)

    def stream(self, *args, **kwargs):
        """Check accumulated text before releasing each chunk."""
        ctx, stream = self._start("stream", args, kwargs)
        text = ""
        try:
            for part in stream:
                if self.output_guardrail is not None:
                    if isinstance(part, str):
                        text += part
                    self._finish(ctx, text if isinstance(part, str) else part)
                yield part
        finally:
            if hasattr(stream, "close"):
                stream.close()

    async def astream(self, *args, **kwargs):
        """Check an asynchronous stream and close it on interruption."""
        ctx, stream = self._start("astream", args, kwargs)
        if inspect.isawaitable(stream):
            stream = await stream
        text = ""
        try:
            async for part in stream:
                if self.output_guardrail is not None:
                    if isinstance(part, str):
                        text += part
                    self._finish(ctx, text if isinstance(part, str) else part)
                yield part
        finally:
            if hasattr(stream, "aclose"):
                await stream.aclose()
