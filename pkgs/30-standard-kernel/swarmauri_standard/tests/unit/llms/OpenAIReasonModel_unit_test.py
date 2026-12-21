import logging
from unittest.mock import patch

import httpx
import pytest

from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.llms.OpenAIReasonModel import OpenAIReasonModel
from swarmauri_standard.messages.HumanMessage import HumanMessage


@pytest.mark.unit
def test_predict_sends_api_key_without_logging_it(caplog):
    key = "sk-proj-test-only-canary"
    model = OpenAIReasonModel(api_key=key)
    conversation = Conversation()
    conversation.add_message(HumanMessage(content="hello"))

    with (
        caplog.at_level(logging.DEBUG),
        patch.object(httpx.Client, "post") as post,
    ):
        post.return_value = httpx.Response(
            200,
            request=httpx.Request("POST", model._BASE_URL),
            json={"choices": [{"message": {"content": "hi"}}]},
        )
        result = model.predict(conversation)

    post.assert_called_once()
    assert post.call_args.kwargs["headers"]["Authorization"] == f"Bearer {key}"
    assert result.history[-1].content == "hi"
    assert key not in caplog.text
