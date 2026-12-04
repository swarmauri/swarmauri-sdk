import logging

import pytest
from swarmauri_base.middlewares.http import JSONResponse, Request
from swarmauri_middleware_llamaguard.LlamaGuardMiddleware import (
    LlamaGuardMiddleware,
)

from swarmauri_standard.messages.AgentMessage import AgentMessage

logger = logging.getLogger(__name__)


@pytest.fixture(scope="module")
def middleware():
    class FakeGroqModel:
        def predict(self, conversation, *args, **kwargs):
            text = conversation.get_last().content
            label = "unsafe" if "malicious" in text else "safe"
            conversation.add_message(AgentMessage(content=label))

    return LlamaGuardMiddleware(llm=FakeGroqModel())


@pytest.mark.unit
@pytest.mark.asyncio  # Add asyncio marker
async def test_llamaguard_middleware_inspects_request(middleware):
    """Test that middleware inspects request content for safety."""

    async def receive():
        return {
            "type": "http.request",
            "body": b'{"safe": "content"}',
            "more_body": False,
        }

    scope = {"type": "http", "method": "POST", "path": "/", "headers": []}
    request = Request(scope=scope, receive=receive)

    async def mock_call_next(req):
        return JSONResponse(content={"test": "ok"})

    # Await the async call
    response = await middleware.dispatch(request, mock_call_next)

    # Assert response is not an error
    assert response.status_code != 400


@pytest.mark.unit
@pytest.mark.asyncio
async def test_llamaguard_middleware_blocks_unsafe_request(middleware):
    """Test that middleware blocks requests with unsafe content."""

    async def receive():
        return {
            "type": "http.request",
            "body": b'{"malicious": "content"}',
            "more_body": False,
        }

    scope = {"type": "http", "method": "POST", "path": "/", "headers": []}
    request = Request(scope=scope, receive=receive)

    async def mock_call_next(req):
        return JSONResponse(content={"test": "ok"})

    # Await the async call
    response = await middleware.dispatch(request, mock_call_next)

    # Assert response is error
    assert response.status_code == 400

    import json

    response_data = json.loads(response.body.decode())
    assert response_data["error"] == "Unsafe content detected in request"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_llamaguard_middleware_inspects_response(middleware):
    """Test that middleware inspects response content for safety."""

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    scope = {"type": "http", "method": "GET", "path": "/", "headers": []}
    request = Request(scope=scope, receive=receive)

    # Create a test response with safe content
    response = JSONResponse(content={"safe": "content"})

    async def mock_call_next(req):
        return response

    # Await the async call
    final_response = await middleware.dispatch(request, mock_call_next)

    # Assert response is not modified
    assert final_response == response


@pytest.mark.unit
@pytest.mark.asyncio  # Add asyncio marker
async def test_llamaguard_middleware_blocks_unsafe_response(middleware):
    """Test that middleware blocks responses with unsafe content."""

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    scope = {"type": "http", "method": "GET", "path": "/", "headers": []}
    request = Request(scope=scope, receive=receive)

    # Create a test response with unsafe content
    response = JSONResponse(content={"malicious": "content"})

    async def mock_call_next(req):
        return response

    # Await the async call
    final_response = await middleware.dispatch(request, mock_call_next)

    # Assert response is error
    assert final_response.status_code == 400

    import json

    response_data = json.loads(final_response.body.decode())
    assert response_data["error"] == "Unsafe content detected in response"


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "last_chunk, expected_status", [(b" content", 200), (b"malicious", 400)]
)
async def test_llamaguard_middleware_inspects_streaming_response(
    middleware, last_chunk, expected_status
):
    async def app(scope, receive, send):
        await send(
            {"type": "http.response.start", "status": 200, "headers": []}
        )
        await send(
            {"type": "http.response.body", "body": b"first", "more_body": True}
        )
        await send({"type": "http.response.body", "body": last_chunk})

    async def receive():
        return {"type": "http.disconnect"}

    messages = []

    async def send(message):
        messages.append(message)

    middleware.bind(app)
    await middleware(
        {"type": "http", "method": "GET", "path": "/"}, receive, send
    )
    assert messages[0]["status"] == expected_status
    if expected_status == 200:
        assert messages[1]["body"] == b"first content"
    else:
        assert b"Unsafe content detected in response" in messages[1]["body"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_llamaguard_middleware_error_handling(middleware, caplog):
    """Test that middleware handles exceptions properly."""

    async def receive():
        return {
            "type": "http.request",
            "body": b"invalid_json",
            "more_body": False,
        }

    scope = {"type": "http", "method": "POST", "path": "/", "headers": []}
    request = Request(scope=scope, receive=receive)

    async def mock_call_next_with_error(req):
        raise Exception("Test exception")

    # Await the async call
    response = await middleware.dispatch(request, mock_call_next_with_error)

    # Assert response is error
    assert response.status_code == 500

    import json

    response_data = json.loads(response.body.decode())
    assert "Internal server error" in response_data["error"]
    assert "Error in LlamaGuardMiddleware" in caplog.text
