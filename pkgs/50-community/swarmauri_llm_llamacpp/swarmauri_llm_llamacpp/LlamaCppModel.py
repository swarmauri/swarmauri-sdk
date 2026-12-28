import asyncio
import json
from typing import Any, AsyncIterator, Dict, Iterator, List, Optional

import httpx
from pydantic import Field
from swarmauri_core.inference import IBufferedInference
from swarmauri_base.ComponentBase import ComponentBase, SubclassUnion
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.messages.MessageBase import MessageBase

from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_retry_http import retry_on_status_codes


@ComponentBase.register_type(LLMBase, "LlamaCppModel")
class LlamaCppModel(LLMBase):
    """Connect to a running llama.cpp endpoint or inject buffered inference.

    Set BASE_URL to the API root including /v1. With an injected client,
    configure allowed_models explicitly and manage the transport externally.
    """

    BASE_URL: str = "http://localhost:8080/v1"
    inference: IBufferedInference | None = Field(
        default=None, exclude=True, repr=False
    )

    def __init__(self, **data):
        super().__init__(**data)
        self.allowed_models = self.allowed_models or self.get_allowed_models()
        if not self.allowed_models:
            raise ValueError("No models available")
        self.name = self.name or self.allowed_models[0]

    def _options(self):
        if self.inference is not None:
            raise NotImplementedError(
                "Injected inference supports buffered requests only"
            )
        return {
            "base_url": self.BASE_URL,
            "timeout": self.timeout,
            "headers": self._auth_headers(),
        }

    def _auth_headers(self):
        if self.api_key:
            return {
                "Authorization": f"Bearer {self.api_key.get_secret_value()}"
            }
        return {}

    def _bound_payload(self, payload):
        if payload.get("model", self.name) != self.name:
            raise ValueError("Requested model differs from configured model")
        if payload.get("stream"):
            raise ValueError("Use stream or astream for streaming")
        return {**payload, "model": self.name}

    def complete(self, payload: dict, *, headers: dict | None = None) -> dict:
        """Return the full assistant message, including tool calls."""
        payload = self._bound_payload(payload)
        if self.inference is not None:
            return self.inference.complete(
                payload, headers={**self._auth_headers(), **(headers or {})}
            )
        with httpx.Client(**self._options()) as client:
            response = client.post(
                "/chat/completions", json=payload, headers=headers
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]

    async def acomplete(
        self, payload: dict, *, headers: dict | None = None
    ) -> dict:
        """Return an assistant message using the asynchronous transport."""
        payload = self._bound_payload(payload)
        if self.inference is not None:
            return await self.inference.acomplete(
                payload, headers={**self._auth_headers(), **(headers or {})}
            )
        async with httpx.AsyncClient(**self._options()) as client:
            response = await client.post(
                "/chat/completions", json=payload, headers=headers
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]

    def _format_messages(
        self, messages: List[SubclassUnion[MessageBase]]
    ) -> List[Dict[str, str]]:
        """
        Formats conversation history into a list of dictionaries suitable for
        API requests.

        Args:
            messages (List[SubclassUnion[MessageBase]]): The conversation
            history.

        Returns:
            List[Dict[str, str]]: Formatted message list.
        """
        message_properties = ["content", "role", "name"]
        return [
            message.model_dump(include=message_properties, exclude_none=True)
            for message in messages
        ]

    def _create_request_payload(
        self,
        formatted_messages: List[Dict[str, str]],
        temperature: float,
        max_tokens: int,
        enable_json: bool,
        stop: Optional[List[str]] = None,
        stream: bool = False,
    ) -> Dict[str, Any]:
        """
        Creates the payload for the API request.

        Args:
            formatted_messages (List[Dict[str, str]]): Formatted messages for
            the conversation.
            temperature (float): Sampling temperature for the response.
            max_tokens (int): Maximum number of tokens to generate.
            enable_json (bool): Whether to enable JSON response format.
            stop (Optional[List[str]]): Stop sequences.
            stream (bool): Whether to stream the response.

        Returns:
            Dict[str, Any]: Payload for the API request.
        """
        payload = {
            "model": self.name,
            "messages": formatted_messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "top_p": 1,
            "frequency_penalty": 0,
            "presence_penalty": 0,
            "stream": stream,
        }

        if stop:
            payload["stop"] = stop

        if enable_json:
            payload["response_format"] = {"type": "json_object"}

        return payload

    @retry_on_status_codes((429, 529), max_retries=1)
    def predict(
        self,
        conversation: Conversation,
        temperature: float = 0.7,
        max_tokens: int = 256,
        enable_json: bool = False,
        stop: Optional[List[str]] = None,
    ) -> Conversation:
        """
        Sends a synchronous request to generate a response from the model.

        Args:
            conversation (Conversation): The conversation object containing
            message history.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            enable_json (bool): Flag for enabling JSON response format.
            stop (Optional[List[str]]): Stop sequences for the response.

        Returns:
            Conversation: Updated conversation with the model's response.
        """
        formatted_messages = self._format_messages(conversation.history)
        payload = self._create_request_payload(
            formatted_messages, temperature, max_tokens, enable_json, stop
        )

        message_content = (self.complete(payload))["content"]
        conversation.add_message(AgentMessage(content=message_content))

        return conversation

    @retry_on_status_codes((429, 529), max_retries=1)
    async def apredict(
        self,
        conversation: Conversation,
        temperature: float = 0.7,
        max_tokens: int = 256,
        enable_json: bool = False,
        stop: Optional[List[str]] = None,
    ) -> Conversation:
        """
        Sends an asynchronous request to generate a response from the model.

        Args:
            conversation (Conversation): The conversation object containing
            message history.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            enable_json (bool): Flag for enabling JSON response format.
            stop (Optional[List[str]]): Stop sequences for the response.

        Returns:
            Conversation: Updated conversation with the model's response.
        """
        formatted_messages = self._format_messages(conversation.history)
        payload = self._create_request_payload(
            formatted_messages, temperature, max_tokens, enable_json, stop
        )

        message_content = (await self.acomplete(payload))["content"]
        conversation.add_message(AgentMessage(content=message_content))

        return conversation

    @retry_on_status_codes((429, 529), max_retries=1)
    def stream(
        self,
        conversation: Conversation,
        temperature: float = 0.7,
        max_tokens: int = 256,
        stop: Optional[List[str]] = None,
    ) -> Iterator[str]:
        """
        Streams response content from the model synchronously.

        Args:
            conversation (Conversation): The conversation object containing
            message history.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            stop (Optional[List[str]]): Stop sequences for the response.

        Yields:
            str: Chunks of content from the model's response.
        """
        formatted_messages = self._format_messages(conversation.history)
        payload = self._create_request_payload(
            formatted_messages,
            temperature,
            max_tokens,
            False,
            stop,
            stream=True,
        )

        with (
            httpx.Client(**self._options()) as client,
            client.stream(
                "POST", "/chat/completions", json=payload
            ) as response,
        ):
            response.raise_for_status()
            collected_content = []

            for line in response.iter_lines():
                # Convert bytes to string if necessary
                if isinstance(line, bytes):
                    line = line.decode("utf-8")

                if line.startswith("data: "):
                    line = line[6:]  # Remove 'data: ' prefix
                    if line != "[DONE]":
                        chunk = json.loads(line)
                        if chunk["choices"][0]["delta"].get("content"):
                            content = chunk["choices"][0]["delta"]["content"]
                            collected_content.append(content)
                            yield content

        full_content = "".join(collected_content)
        conversation.add_message(AgentMessage(content=full_content))

    @retry_on_status_codes((429, 529), max_retries=1)
    async def astream(
        self,
        conversation: Conversation,
        temperature: float = 0.7,
        max_tokens: int = 256,
        stop: Optional[List[str]] = None,
    ) -> AsyncIterator[str]:
        """
        Streams response content from the model asynchronously.

        Args:
            conversation (Conversation): The conversation object containing
            message history.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            stop (Optional[List[str]]): Stop sequences for the response.

        Yields:
            str: Chunks of content from the model's response.
        """
        formatted_messages = self._format_messages(conversation.history)
        payload = self._create_request_payload(
            formatted_messages,
            temperature,
            max_tokens,
            False,
            stop,
            stream=True,
        )

        async with (
            httpx.AsyncClient(**self._options()) as client,
            client.stream(
                "POST", "/chat/completions", json=payload
            ) as response,
        ):
            response.raise_for_status()
            collected_content = []

            async for line in response.aiter_lines():
                if line.startswith("data: "):
                    line = line[6:]  # Remove 'data: ' prefix
                    if line != "[DONE]":
                        chunk = json.loads(line)
                        if chunk["choices"][0]["delta"].get("content"):
                            content = chunk["choices"][0]["delta"]["content"]
                            collected_content.append(content)
                            yield content

        full_content = "".join(collected_content)
        conversation.add_message(AgentMessage(content=full_content))

    def batch(
        self,
        conversations: List[Conversation],
        temperature: float = 0.7,
        max_tokens: int = 256,
        enable_json: bool = False,
        stop: Optional[List[str]] = None,
    ) -> List[Conversation]:
        """
        Processes multiple conversations in batch synchronously.

        Args:
            conversations (List[Conversation]): List of conversation objects.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            enable_json (bool): Flag for enabling JSON response format.
            stop (Optional[List[str]]): Stop sequences for responses.

        Returns:
            List[Conversation]: List of updated conversations with model
            responses.
        """
        return [
            self.predict(
                conv,
                temperature=temperature,
                max_tokens=max_tokens,
                enable_json=enable_json,
                stop=stop,
            )
            for conv in conversations
        ]

    async def abatch(
        self,
        conversations: List[Conversation],
        temperature: float = 0.7,
        max_tokens: int = 256,
        enable_json: bool = False,
        stop: Optional[List[str]] = None,
        max_concurrent: int = 5,
    ) -> List[Conversation]:
        """
        Processes multiple conversations asynchronously, with concurrency
        control.

        Args:
            conversations (List[Conversation]): List of conversation objects.
            temperature (float): Sampling temperature for response generation.
            max_tokens (int): Maximum number of tokens to generate.
            enable_json (bool): Flag for enabling JSON response format.
            stop (Optional[List[str]]): Stop sequences for responses.
            max_concurrent (int): Maximum number of concurrent tasks.

        Returns:
            List[Conversation]: List of updated conversations with model
            responses.
        """
        semaphore = asyncio.Semaphore(max_concurrent)

        async def process_conversation(conv: Conversation) -> Conversation:
            async with semaphore:
                return await self.apredict(
                    conv,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    enable_json=enable_json,
                    stop=stop,
                )

        tasks = [process_conversation(conv) for conv in conversations]
        return await asyncio.gather(*tasks)

    def get_allowed_models(self) -> List[str]:
        """
        Queries the LLMProvider API endpoint to get the list of allowed models.

        Returns:
            List[str]: List of allowed model identifiers.
        """
        if self.inference is not None:
            if not self.allowed_models:
                raise ValueError("Set allowed_models for injected inference")
            return list(self.allowed_models)
        with httpx.Client(**self._options()) as client:
            response = client.get("/models")
            response.raise_for_status()
            models = response.json()
        if isinstance(models, dict):
            models = models["data"]
        return [model["id"] for model in models]
