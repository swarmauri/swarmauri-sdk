from logging import getLogger
from os import getenv
from typing import Any, Literal, Optional

from swarmauri_base.middlewares.http import (
    CallNext,
    JSONResponse,
    RequestProtocol,
    ResponseProtocol,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.middlewares.MiddlewareBase import MiddlewareBase

from swarmauri_standard.conversations.Conversation import Conversation
from swarmauri_standard.messages.HumanMessage import HumanMessage
from swarmauri_standard.messages.SystemMessage import SystemMessage

logger = getLogger(__name__)


@ComponentBase.register_type(MiddlewareBase, "LlamaGuardMiddleware")
class LlamaGuardMiddleware(MiddlewareBase, ComponentBase):
    """Middleware for inspecting and filtering unsafe content using Groq's
    ``llama-guard-3-8b`` model.

    This middleware integrates the :class:`~swarmauri_llm_groq.GroqModel`
    running the ``llama-guard-3-8b`` model to ensure that both incoming
    requests
    and outgoing responses are free from unsafe or malicious content. It
    provides a robust layer of security by inspecting both request and response
    payloads.

    Attributes:
        type: Literal["LlamaGuardMiddleware"] = "LlamaGuardMiddleware"
        llm: Optional[Any] -- Instance of GroqModel for content
        inspection
    """

    type: Literal["LlamaGuardMiddleware"] = "LlamaGuardMiddleware"
    llm: Optional[Any] = None

    def __init__(
        self,
        llm: Optional[Any] = None,
        api_key: Optional[str] = None,
        **kwargs: Any,
    ) -> None:
        """Initialize the LlamaGuardMiddleware with a GroqModel instance.
        Reads GROQ_API_KEY from environment if api_key not provided."""
        super().__init__(**kwargs)

        key = api_key or getenv("GROQ_API_KEY")

        if llm is not None:
            self.llm = llm
        elif key:
            try:
                from swarmauri_llm_groq import GroqModel
            except ImportError as exc:
                raise ImportError(
                    "Install swarmauri_middleware_llamaguard[groq] "
                    "for API key authentication or supply an llm."
                ) from exc

            self.llm = GroqModel(
                api_key=key,
                allowed_models=["llama-guard-3-8b"],
                name="llama-guard-3-8b",
            )
        else:
            self.llm = None
            logger.warning(
                (
                    "LlamaGuardMiddleware initialized without LLM - safety "
                    "checks "
                    "disabled"
                )
            )

        self.logger = logger

    def _is_safe(self, content: bytes) -> bool:
        """Run the content through the Groq ``llama-guard-3-8b`` model."""
        if self.llm is None:
            logger.warning("No LLM configured - defaulting to safe content")
            return True

        text = content.decode("utf-8", errors="ignore")
        conversation = Conversation()
        conversation.add_message(
            SystemMessage(
                content=(
                    "You are a safety inspector. Determine if the content is "
                    "safe "
                    "or unsafe."
                )
            )
        )
        conversation.add_message(HumanMessage(content=text))

        try:
            self.llm.predict(conversation=conversation)
            result = conversation.get_last().content
            if not isinstance(result, str):
                result = str(result)
            return "unsafe" not in result.lower()
        except Exception as exc:
            self.logger.error(f"GroqModel error: {exc}")
            return False

    async def dispatch(
        self, request: RequestProtocol, call_next: CallNext
    ) -> ResponseProtocol:
        """Dispatches the request to the next middleware in the chain after
        inspection."""
        # Inspect incoming request body for unsafe content
        if request.method in ["POST", "PUT", "PATCH"]:
            request_body = await request.body()
            if not self._is_safe(request_body):
                return JSONResponse(
                    status_code=400,
                    content={"error": "Unsafe content detected in request"},
                )

        try:
            response = await call_next(request)
            if response.body and not self._is_safe(bytes(response.body)):
                return JSONResponse(
                    status_code=400,
                    content={"error": "Unsafe content detected in response"},
                )
            return response

        except Exception as e:
            self.logger.error(f"Error in LlamaGuardMiddleware: {str(e)}")
            return JSONResponse(
                status_code=500,
                content={
                    "error": "Internal server error during content inspection"
                },
            )
