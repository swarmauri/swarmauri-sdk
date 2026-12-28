from unittest.mock import Mock
import pytest
from swarmauri_core.transports.i_http_client import IHttpClient
from swarmauri_inference_chatcompletions import ChatCompletionsClient


@pytest.mark.unit
async def test_sync_and_async_wire_contract():
    transport = Mock(spec=IHttpClient)
    api = ChatCompletionsClient(transport)
    response = transport.request.return_value
    transport.arequest.return_value = response
    message = {"role": "assistant", "content": "result"}
    response.json.return_value = {"choices": [{"message": message}]}
    assert api.complete({}) == await api.acomplete({}) == message
    assert transport.request.call_args == transport.arequest.await_args
    response.json.return_value = {"choices": [{"finish_reason": "length"}]}
    with pytest.raises(ValueError, match="Incomplete"):
        await api.acomplete({})
