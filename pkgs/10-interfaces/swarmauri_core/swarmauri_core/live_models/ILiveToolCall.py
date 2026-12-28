"""Live tool-call interface."""

from typing import Any, Mapping, Protocol, runtime_checkable


@runtime_checkable
class ILiveToolCall(Protocol):
    call_id: str
    tool_name: str
    arguments: Mapping[str, Any]
    result_for: str | None
