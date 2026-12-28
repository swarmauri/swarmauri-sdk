import asyncio
import inspect
import json
from typing import (
    Any,
    AsyncIterator,
    ClassVar,
    Dict,
    FrozenSet,
    Iterator,
    List,
    Optional,
    Type,
)

import httpx
from swarmauri_core.inference import IBufferedInference
from jsonschema import validate
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.DynamicBase import SubclassUnion
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_base.schema_converters.SchemaConverterBase import (
    SchemaConverterBase,
)
from swarmauri_base.tool_llms.ToolLLMBase import ToolLLMBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.conversations.IConversation import IConversation

from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.messages.AgentMessage import AgentMessage
from swarmauri_standard.messages.FunctionMessage import FunctionMessage
from swarmauri_schemaconverter_openai.OpenAISchemaConverter import (
    OpenAISchemaConverter,
)
from swarmauri_standard.toolkits.Toolkit import Toolkit
from swarmauri_retry_http import retry_on_status_codes


@ComponentBase.register_type()
class ToolLLM(ToolLLMBase):
    inference: IBufferedInference | None = Field(
        default=None, exclude=True, repr=False
    )
    schema_converter: SchemaConverterBase | None = Field(
        default=None, exclude=True
    )
    system_prompt: str = ""
    tool_choice: str | dict[str, Any] = "auto"
    max_tool_calls: int | None = Field(default=None, gt=0)
    temperature: float = Field(default=0.7, ge=0)
    max_tokens: int = Field(default=1024, gt=0)

    capabilities: ClassVar[FrozenSet[str]] = frozenset(
        {"chat_completions", "tools", "streaming"}
    )

    def __init__(self, **data: dict[str, Any]) -> None:
        """
        Initialize the tool model class with the provided data.

        Args:
            **data: Arbitrary keyword arguments containing initialization data.
        """
        super().__init__(**data)
        self._headers = self._build_headers()
        self.allowed_models = self.allowed_models or self.get_allowed_models()

    def _build_headers(self) -> Dict[str, str]:
        """Build request headers, allowing provider subclasses to override."""
        headers = {"Content-Type": "application/json"}
        if self.api_key is not None:
            headers["Authorization"] = (
                f"Bearer {self.api_key.get_secret_value()}"
            )
        return headers

    def _build_endpoint(self) -> str:
        """Return the complete inference endpoint."""
        if not self.BASE_URL:
            raise ValueError("BASE_URL must identify an inference endpoint")
        return self.BASE_URL

    def _build_payload(
        self,
        messages: List[Dict[str, Any]],
        *,
        toolkit: Optional[Toolkit],
        tool_choice: str | dict[str, Any] | None,
        temperature: float,
        max_tokens: int,
        stream: bool = False,
    ) -> Dict[str, Any]:
        """Build an OpenAI-compatible tool-calling payload."""
        payload: Dict[str, Any] = {
            "model": self.name,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if toolkit is not None:
            payload["tools"] = self._schema_convert_tools(toolkit.tools)
            payload["tool_choice"] = tool_choice or self.tool_choice
        if stream:
            payload["stream"] = True
        return payload

    def _parse_response(self, response_data: Dict[str, Any]) -> Dict[str, Any]:
        """Return the first provider message from a completion response."""
        return response_data["choices"][0]["message"]

    def _parse_stream_chunk(self, line: str) -> Optional[str]:
        """Parse text from one server-sent completion event."""
        if not line.startswith("data: "):
            return None
        payload = line[6:].strip()
        if not payload or payload == "[DONE]":
            return None
        try:
            chunk = json.loads(payload)
        except json.JSONDecodeError:
            return None
        choices = chunk.get("choices") or []
        if not choices:
            return None
        return (choices[0].get("delta") or {}).get("content")

    def get_schema_converter(self) -> SchemaConverterBase:
        return self.schema_converter or OpenAISchemaConverter()

    def _schema_convert_tools(
        self, tools: Dict[str, SubclassUnion[ToolBase]]
    ) -> List[Dict[str, Any]]:
        converter = self.get_schema_converter()
        return [converter.convert(tools[tool]) for tool in tools]

    def _format_messages(
        self, messages: List[Type[MessageBase]]
    ) -> List[Dict[str, str]]:
        message_properties = [
            "content",
            "role",
            "name",
            "tool_call_id",
            "tool_calls",
        ]
        return [
            m.model_dump(include=message_properties, exclude_none=True)
            for m in messages
        ]

    def _validated_calls(self, calls, toolkit):
        if (
            self.max_tool_calls is not None
            and len(calls) > self.max_tool_calls
        ):
            raise ValueError("Too many tool calls")
        prepared = []
        seen = set()
        for call in calls:
            ident = call.get("id")
            if (
                not isinstance(ident, str)
                or not ident
                or ident in seen
                or call.get("type", "function") != "function"
            ):
                raise ValueError(
                    "Expected a uniquely identified function call"
                )
            seen.add(ident)
            function = call["function"]
            name = function["name"]
            tool = toolkit.get_tool_by_name(name)
            args = json.loads(function["arguments"])
            if not isinstance(args, dict):
                raise ValueError("Tool arguments must be a JSON object")
            schema = self.get_schema_converter().convert(tool)["function"][
                "parameters"
            ]
            validate(args, {"additionalProperties": False, **schema})
            prepared.append((ident, name, tool, args))
        return prepared

    @staticmethod
    def _result(ident, name, value):
        return {
            "role": "tool",
            "name": name,
            "tool_call_id": ident,
            "content": value if isinstance(value, str) else json.dumps(value),
        }

    def _process_tool_calls(self, tool_calls, toolkit, messages):
        for ident, name, tool, args in self._validated_calls(
            tool_calls or [], toolkit
        ):
            result = tool(**args)
            if inspect.isawaitable(result):
                if inspect.iscoroutine(result):
                    result.close()
                raise TypeError("Use apredict for asynchronous tools")
            messages.append(self._result(ident, name, result))
        return messages

    async def _aprocess_tool_calls(self, tool_calls, toolkit, messages):
        for ident, name, tool, args in self._validated_calls(
            tool_calls or [], toolkit
        ):
            result = tool(**args)
            if inspect.isawaitable(result):
                result = await result
            messages.append(self._result(ident, name, result))
        return messages

    @staticmethod
    def _get_function_messages(
        messages: List[Dict[str, Any]],
    ) -> List[FunctionMessage]:
        """Create conversation messages from provider tool results."""
        return [
            FunctionMessage(
                tool_call_id=message["tool_call_id"],
                name=message["name"],
                content=message["content"],
            )
            for message in messages
            if message["role"] == "tool"
        ]

    def _request(
        self, conversation, toolkit, tool_choice, temperature, max_tokens
    ):
        messages = self._format_messages(conversation.history)
        if self.system_prompt:
            messages.insert(
                0, {"role": "system", "content": self.system_prompt}
            )
        return self._build_payload(
            messages,
            toolkit=toolkit,
            tool_choice=tool_choice,
            temperature=self.temperature
            if temperature is None
            else temperature,
            max_tokens=self.max_tokens if max_tokens is None else max_tokens,
        )

    @staticmethod
    def _answer(conversation, message):
        content = message.get("content")
        if (
            message.get("tool_calls")
            or not isinstance(content, str)
            or not content.strip()
        ):
            raise ValueError("Expected a final text answer")
        conversation.add_message(AgentMessage(content=content))
        return conversation

    def _turn(self, conversation, payload, message):
        calls = message.get("tool_calls") or []
        choice = payload.get("tool_choice")
        if not calls:
            if choice == "required" or isinstance(choice, dict):
                raise ValueError("Missing required tool call")
            self._answer(conversation, message)
        elif choice == "none":
            raise ValueError("Unexpected tool call")
        elif isinstance(choice, dict) and any(
            c["function"]["name"] != choice["function"]["name"] for c in calls
        ):
            raise ValueError("Unexpected function name")
        return calls

    def _follow_up(self, conversation, payload, message, results):
        conversation.add_message(
            AgentMessage(
                content=message.get("content"),
                tool_calls=message["tool_calls"],
            )
        )
        conversation.add_messages(self._get_function_messages(results))
        assistant = {
            "role": "assistant",
            "content": message.get("content"),
            "tool_calls": message["tool_calls"],
        }
        follow = {
            **payload,
            "messages": [*payload["messages"], assistant, *results],
        }
        follow.pop("tools", None)
        follow.pop("tool_choice", None)
        return follow

    @retry_on_status_codes()
    def _complete(self, payload):
        # Retry each HTTP request separately to avoid replaying tools.
        headers = self._build_headers()
        if self.inference is not None:
            return self.inference.complete(payload, headers=headers)
        with httpx.Client(timeout=self.timeout) as client:
            response = client.post(
                self._build_endpoint(), headers=headers, json=payload
            )
            response.raise_for_status()
            return self._parse_response(response.json())

    def predict(
        self,
        conversation: Conversation,
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        multiturn: bool = True,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> IConversation:
        """Run tools once and optionally summarize their results."""
        payload = self._request(
            conversation, toolkit, tool_choice, temperature, max_tokens
        )
        message = self._complete(payload)
        calls = self._turn(conversation, payload, message)
        if calls:
            results = self._process_tool_calls(calls, toolkit, [])
            follow = self._follow_up(conversation, payload, message, results)
            if multiturn:
                self._answer(conversation, self._complete(follow))
        return conversation

    @retry_on_status_codes()
    async def _acomplete(self, payload):
        # Retry each HTTP request separately to avoid replaying tools.
        headers = self._build_headers()
        if self.inference is not None:
            return await self.inference.acomplete(payload, headers=headers)
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(
                self._build_endpoint(), headers=headers, json=payload
            )
            response.raise_for_status()
            return self._parse_response(response.json())

    async def apredict(
        self,
        conversation: Conversation,
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        multiturn: bool = True,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> IConversation:
        """Run tools once and optionally summarize their results."""
        payload = self._request(
            conversation, toolkit, tool_choice, temperature, max_tokens
        )
        message = await self._acomplete(payload)
        calls = self._turn(conversation, payload, message)
        if calls:
            results = await self._aprocess_tool_calls(calls, toolkit, [])
            follow = self._follow_up(conversation, payload, message, results)
            if multiturn:
                self._answer(conversation, await self._acomplete(follow))
        return conversation

    def stream(
        self,
        conversation: Conversation,
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> Iterator[str]:
        """
        Streams response from OpenAI model in real-time.

        Parameters:
            conversation (Conversation): Conversation instance with message
            history.
            toolkit (Tookit): Optional toolkit for tool conversion.
            tool_choice: Tool selection strategy.
            temperature (float): Sampling temperature.
            max_tokens (int): Maximum token limit.

        Yields:
            Iterator[str]: Streamed response content.
        """

        if self.inference is not None:
            raise NotImplementedError(
                "Buffered inference requires predict or apredict"
            )
        payload = self._request(
            conversation, toolkit, tool_choice, temperature, max_tokens
        )
        message = self._complete(payload)
        calls = self._turn(conversation, payload, message)
        if not calls:
            yield message["content"]
            return
        results = self._process_tool_calls(calls, toolkit, [])
        payload = self._follow_up(conversation, payload, message, results)
        payload["stream"] = True

        message_content = ""
        with httpx.Client(timeout=self.timeout) as client:
            with client.stream(
                "POST",
                self._build_endpoint(),
                headers=self._build_headers(),
                json=payload,
            ) as response:
                response.raise_for_status()
                for line in response.iter_lines():
                    delta = self._parse_stream_chunk(line)
                    if delta is not None:
                        message_content += delta
                        yield delta

        conversation.add_message(AgentMessage(content=message_content))

    async def astream(
        self,
        conversation: Conversation,
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> AsyncIterator[str]:
        """
        Asynchronously streams response from Groq model.

        Parameters:
            conversation (Conversation): Conversation instance with message
            history.
            toolkit (Tookit): Optional toolkit for tool conversion.
            tool_choice (dict[str, Any]): Tool selection strategy.
            temperature (float): Sampling temperature.
            max_tokens (int): Maximum token limit.

        Yields:
            AsyncIterator[str]: Streamed response content.
        """
        if self.inference is not None:
            raise NotImplementedError(
                "Buffered inference requires predict or apredict"
            )
        payload = self._request(
            conversation, toolkit, tool_choice, temperature, max_tokens
        )
        message = await self._acomplete(payload)
        calls = self._turn(conversation, payload, message)
        if not calls:
            yield message["content"]
            return
        results = await self._aprocess_tool_calls(calls, toolkit, [])
        payload = self._follow_up(conversation, payload, message, results)
        payload["stream"] = True

        message_content = ""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            async with client.stream(
                "POST",
                self._build_endpoint(),
                headers=self._build_headers(),
                json=payload,
            ) as agent_response:
                agent_response.raise_for_status()
                async for line in agent_response.aiter_lines():
                    delta = self._parse_stream_chunk(line)
                    if delta is not None:
                        message_content += delta
                        yield delta
        conversation.add_message(AgentMessage(content=message_content))

    def batch(
        self,
        conversations: List[Conversation],
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> List[Conversation]:
        """
        Processes a batch of conversations and generates responses for each
        sequentially.

        Args:
            conversations (List[Conversation]): List of conversations to
            process.
            temperature (float): Sampling temperature for response diversity.
            tool_choice dict[str, Any]): Tool selection strategy.
            toolkit (Tookit): Optional toolkit for tool conversion.
            max_tokens (int): Maximum tokens for each response.

        Returns:
            List[IConversation]: List of updated conversations with model
            responses.
        """
        return [
            self.predict(
                conv,
                toolkit=toolkit,
                tool_choice=tool_choice,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            for conv in conversations
        ]

    async def abatch(
        self,
        conversations: List[Conversation],
        toolkit: Toolkit,
        tool_choice: str | dict[str, Any] | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        max_concurrent: int = 5,
    ) -> List[Conversation]:
        """
        Async method for processing a batch of conversations concurrently.

        Args:
            conversations (List[Conversation]): List of conversations to
            process.
            temperature (float): Sampling temperature for response diversity.
            tool_choice (dict[str, Any]): Tool selection strategy.
            toolkit (Tookit): Optional toolkit for tool conversion.s
            max_tokens (int): Maximum tokens for each response.
            max_concurrent (int): Maximum number of concurrent requests.

        Returns:
            List[Conversation]: List of updated conversations with model
            responses.
        """
        semaphore = asyncio.Semaphore(max_concurrent)

        async def process_conversation(conv):
            async with semaphore:
                return await self.apredict(
                    conv,
                    toolkit=toolkit,
                    tool_choice=tool_choice,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )

        tasks = [process_conversation(conv) for conv in conversations]
        return await asyncio.gather(*tasks)

    def get_allowed_models(self) -> List[str]:
        """
        Get the list of allowed models for the OpenAI API.

        Returns:
            List[str]: List of allowed models.
        """
        return self._get_models()

    def _get_models(self) -> List[str]:
        """Provider hook for model discovery without placeholder names."""
        return []
