from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.models.ITextGenerationModel import IGenerationResult


@ComponentBase.register_model()
class GenerationResultBase(IGenerationResult, ComponentBase):
    """Validated immutable GenerationResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GenerationResultBase"] = "GenerationResultBase"
    resource: Literal["GenerationResult"] = (
        ResourceTypes.GENERATION_RESULT.value
    )
    text: str
    input_tokens: int
    output_tokens: int

    def __init__(self, *args, **data):
        bind_fields(IGenerationResult, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IGenerationResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGenerationResult, self
        ) == identity(IGenerationResult, other)

    def __hash__(self):
        return hash(identity(IGenerationResult, self))

    def __post_init__(self):
        if not isinstance(self.text, str) or any(
            (
                type(n) is not int or n < 0
                for n in (self.input_tokens, self.output_tokens)
            )
        ):
            raise ValueError("Invalid model receipt")
