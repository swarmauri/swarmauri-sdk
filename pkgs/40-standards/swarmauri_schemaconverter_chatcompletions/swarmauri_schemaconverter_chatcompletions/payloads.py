"""Convert conversation and tool inputs to Chat Completions wire payloads."""

from typing import Any, Dict, List, Optional


def format_messages(messages: List[Any]) -> List[Dict[str, Any]]:
    properties = ["content", "role", "name", "tool_call_id", "tool_calls"]
    return [
        message.model_dump(include=properties, exclude_none=True)
        for message in messages
    ]


def chat_payload(
    model: Any,
    messages: List[Dict[str, Any]],
    *,
    temperature: float,
    max_tokens: int,
    top_p: float,
    enable_json: bool,
    stop: Optional[List[str]],
    stream: bool = False,
) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "model": model.name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "top_p": top_p,
        "stop": stop or [],
    }
    if enable_json:
        payload["response_format"] = {"type": "json_object"}
    if stream:
        payload["stream"] = True
        if model.include_usage:
            payload["stream_options"] = {"include_usage": True}
    return payload


def tool_payload(
    model: Any,
    messages: List[Dict[str, Any]],
    toolkit: Any,
    tool_choice: Any,
    temperature: float,
    max_tokens: int,
    stream: bool = False,
) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "model": model.name,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if toolkit is not None:
        payload["tools"] = model._schema_convert_tools(toolkit.tools)
        payload["tool_choice"] = tool_choice or "auto"
    if stream:
        payload["stream"] = True
    return payload
