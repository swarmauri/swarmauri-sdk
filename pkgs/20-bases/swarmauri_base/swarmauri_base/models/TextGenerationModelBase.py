from swarmauri_base._record_factory import record_factory
from swarmauri_base.models.GenerationResultBase import GenerationResultBase
from swarmauri_base.ComponentBase import ComponentBase
from abc import abstractmethod
from swarmauri_base.guardrails.GuardrailContextBase import GuardrailContextBase
from swarmauri_core.guardrails import IGuardrail
from swarmauri_base.guardrails.enforcement import enforce_all
from pydantic import Field
from .ModelBase import ModelBase
from swarmauri_core.models.ITextGenerationModel import (
    IGenerationRequest,
    IGenerationResult,
    ITextGenerationModel,
)


@ComponentBase.register_model()
class TextGenerationModelBase(ITextGenerationModel, ModelBase):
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
                self.guardrail_factory(
                    GuardrailContextBase, "swarmauri.guardrail_contexts"
                )(
                    "generate",
                    metadata={
                        "input_tokens": len(ids),
                        "max_tokens": request.max_tokens,
                    },
                ),
            )
        result = record_factory(
            GenerationResultBase, "swarmauri.generation_results"
        )(*self.complete(ids, max_tokens=request.max_tokens))
        if (
            result.input_tokens != len(ids)
            or result.output_tokens > request.max_tokens
        ):
            raise ValueError("Invalid token accounting")
        return result
