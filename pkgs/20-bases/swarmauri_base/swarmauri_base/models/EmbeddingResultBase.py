from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.models.IEmbeddingModel import IEmbeddingResult
from math import isfinite
from swarmauri_core.measurements.types import RealVector


@ComponentBase.register_model()
class EmbeddingResultBase(IEmbeddingResult, ComponentBase):
    """Validated immutable EmbeddingResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EmbeddingResultBase"] = "EmbeddingResultBase"
    resource: Literal["EmbeddingResult"] = ResourceTypes.EMBEDDING_RESULT.value
    vectors: tuple[RealVector, ...]

    def __init__(self, *args, **data):
        bind_fields(IEmbeddingResult, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IEmbeddingResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEmbeddingResult, self
        ) == identity(IEmbeddingResult, other)

    def __hash__(self):
        return hash(identity(IEmbeddingResult, self))

    def __post_init__(self):
        if (
            not self.vectors
            or not self.vectors[0]
            or len({len(row) for row in self.vectors}) != 1
            or (not all((isfinite(x) for row in self.vectors for x in row)))
        ):
            raise ValueError("Expected aligned nonempty finite vectors")
