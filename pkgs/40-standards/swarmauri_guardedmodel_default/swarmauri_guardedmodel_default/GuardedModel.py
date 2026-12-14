import inspect
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guarded_models import GuardedModelBase


@ComponentBase.register_type(GuardedModelBase, "GuardedModel")
class GuardedModel(GuardedModelBase):
    """Check model requests and optionally responses before exposing them."""

    type: Literal["GuardedModel"] = "GuardedModel"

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
