from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.models.IEmbeddingModel import IEmbeddingRequest


@ComponentBase.register_model()
class EmbeddingRequestBase(IEmbeddingRequest, ComponentBase):
    """Validated immutable EmbeddingRequest value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EmbeddingRequestBase"] = "EmbeddingRequestBase"
    resource: Literal["EmbeddingRequest"] = (
        ResourceTypes.EMBEDDING_REQUEST.value
    )
    texts: tuple[str, ...]

    def __init__(self, *args, **data):
        bind_fields(IEmbeddingRequest, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IEmbeddingRequest)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEmbeddingRequest, self
        ) == identity(IEmbeddingRequest, other)

    def __hash__(self):
        return hash(identity(IEmbeddingRequest, self))

    def __post_init__(self):
        if (
            not isinstance(self.texts, tuple)
            or not self.texts
            or any((not isinstance(t, str) for t in self.texts))
        ):
            raise ValueError("Expected a nonempty tuple of texts")
