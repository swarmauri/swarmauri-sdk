"""Single invocation of a text model, including all framing tokens."""

from abc import abstractmethod
from dataclasses import dataclass
from .IModel import IModel


@dataclass(frozen=True)
class GenerationRequest:
    prompt: str
    max_tokens: int = 400
    input_limit: int = 600

    def __post_init__(self):
        if (
            not isinstance(self.prompt, str)
            or not self.prompt
            or any(
                type(n) is not int or n < 1
                for n in (self.max_tokens, self.input_limit)
            )
        ):
            raise ValueError("Require a prompt and positive token budgets")


@dataclass(frozen=True)
class GenerationResult:
    text: str
    input_tokens: int
    output_tokens: int

    def __post_init__(self):
        if not isinstance(self.text, str) or any(
            type(n) is not int or n < 0
            for n in (self.input_tokens, self.output_tokens)
        ):
            raise ValueError("Invalid model receipt")


class ITextGenerationModel(IModel):
    @abstractmethod
    def generate(self, request: GenerationRequest) -> GenerationResult: ...
