from abc import abstractmethod
from .ModelBase import ModelBase
from swarmauri_core.models.ITextGenerationModel import (
    GenerationRequest,
    GenerationResult,
    ITextGenerationModel,
)


class TextGenerationModelBase(ModelBase, ITextGenerationModel):
    """Count the actual frame before generation. Never retry on invalid usage."""

    @abstractmethod
    def encode(self, packet: bytes) -> tuple[int, ...]: ...
    @abstractmethod
    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]: ...

    def generate(self, request: GenerationRequest) -> GenerationResult:
        ids = self.encode(request.prompt.encode())
        if not ids or len(ids) > request.input_limit:
            raise ValueError("Input exceeds budget or is empty")
        result = GenerationResult(
            *self.complete(ids, max_tokens=request.max_tokens)
        )
        if (
            result.input_tokens != len(ids)
            or result.output_tokens > request.max_tokens
        ):
            raise ValueError("Invalid token accounting")
        return result
