from typing import Protocol, runtime_checkable


@runtime_checkable
class IBufferedInference(Protocol):
    """Return an assistant message from a Chat Completions payload."""

    def complete(
        self, payload: dict, *, headers: dict | None = None
    ) -> dict: ...
    async def acomplete(
        self, payload: dict, *, headers: dict | None = None
    ) -> dict: ...
