"""Buffered Chat Completions exchange independent of model and tool policy."""

from dataclasses import dataclass
from swarmauri_core.transports.i_http_client import IHttpClient


@dataclass(frozen=True)
class ChatCompletionsClient:
    """Keep transport configuration and lifetime with the caller."""

    client: IHttpClient
    path: str = "/v1/chat/completions"

    @staticmethod
    def _message(response):
        response.raise_for_status()
        choices = response.json().get("choices")
        if not choices:
            raise ValueError("Missing completion choices")
        choice = choices[0]
        if choice.get("finish_reason") in ("length", "content_filter"):
            raise ValueError("Incomplete chat completion")
        message = choice.get("message")
        if not isinstance(message, dict):
            raise ValueError("Missing assistant message")
        return message

    def complete(self, payload, *, headers=None):
        """Return the first complete assistant message."""
        return self._message(
            self.client.request(
                "POST", self.path, headers=headers, json=payload
            )
        )

    async def acomplete(self, payload, *, headers=None):
        """Await the first complete assistant message."""
        return self._message(
            await self.client.arequest(
                "POST", self.path, headers=headers, json=payload
            )
        )
