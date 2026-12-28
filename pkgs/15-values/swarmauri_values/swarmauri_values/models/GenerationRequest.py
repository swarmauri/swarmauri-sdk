from pydantic import ConfigDict
from pydantic import BaseModel
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)
from swarmauri_core.models.ITextGenerationModel import IGenerationRequest


class GenerationRequest(IGenerationRequest, BaseModel):
    """Validated immutable GenerationRequest value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    prompt: str
    max_tokens: int = 400
    input_limit: int = 600

    def __init__(self, *args, **data):
        bind_fields(IGenerationRequest, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IGenerationRequest)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGenerationRequest, self
        ) == identity(IGenerationRequest, other)

    def __hash__(self):
        return hash(identity(IGenerationRequest, self))

    def __post_init__(self):
        if (
            not isinstance(self.prompt, str)
            or not self.prompt
            or any(
                (
                    type(n) is not int or n < 1
                    for n in (self.max_tokens, self.input_limit)
                )
            )
        ):
            raise ValueError("Require a prompt and positive token budgets")
