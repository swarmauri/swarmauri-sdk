"""Single invocation of a text model, including all framing tokens."""

from abc import ABC, abstractmethod


from .IModel import IModel


class IGenerationRequest(ABC):
    prompt: str
    max_tokens: int
    input_limit: int

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IGenerationResult(ABC):
    text: str
    input_tokens: int
    output_tokens: int

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class ITextGenerationModel(IModel):
    @abstractmethod
    def generate(self, request: IGenerationRequest) -> IGenerationResult: ...
