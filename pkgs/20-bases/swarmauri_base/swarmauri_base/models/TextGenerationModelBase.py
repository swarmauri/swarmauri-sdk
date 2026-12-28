from swarmauri_base.models.GenerationResult import GenerationResult
from swarmauri_base.ComponentBase import ComponentBase
from abc import abstractmethod
from swarmauri_base.guardrails.GuardrailContext import GuardrailContext
from swarmauri_core.guardrails import IGuardrail
from swarmauri_base.guardrails.enforcement import enforce_all
from pydantic import Field
from swarmauri_core.models import IBoundedGeneration
from .ModelBase import ModelBase
from swarmauri_core.models.ITextGenerationModel import (
    IGenerationRequest,
    IGenerationResult,
    ITextGenerationModel,
)


@ComponentBase.register_model()
class TextGenerationModelBase(
    ITextGenerationModel, IBoundedGeneration, ModelBase
):
    """Count frames before generation and reject invalid usage."""

    token_policy: IGuardrail | None = Field(
        default=None, exclude=True, frozen=True
    )

    @abstractmethod
    def encode(self, packet: bytes) -> tuple[int, ...]: ...
    @abstractmethod
    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]: ...

    def generate(self, request: IGenerationRequest) -> IGenerationResult:
        ids = self.encode(request.prompt.encode())
        if not ids or len(ids) > request.input_limit:
            raise ValueError("Input exceeds budget or is empty")
        if self.token_policy is not None:
            enforce_all(
                (self.token_policy,),
                GuardrailContext(
                    "generate",
                    metadata={
                        "input_tokens": len(ids),
                        "max_tokens": request.max_tokens,
                    },
                ),
            )
        result = GenerationResult(
            *self.complete(ids, max_tokens=request.max_tokens)
        )
        if (
            result.input_tokens != len(ids)
            or result.output_tokens > request.max_tokens
        ):
            raise ValueError("Invalid token accounting")
        return result
