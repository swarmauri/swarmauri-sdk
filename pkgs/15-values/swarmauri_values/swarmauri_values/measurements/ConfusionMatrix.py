from pydantic import BaseModel, ConfigDict
from swarmauri_core.measurements.types import IConfusionMatrix

from swarmauri_values._record_fields import (
    bind_fields,
    domain_fields,
    identity,
)


class ConfusionMatrix(IConfusionMatrix, BaseModel):
    """Validated immutable ConfusionMatrix value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    true_positive: int
    false_positive: int
    false_negative: int
    true_negative: int | None = None

    def __init__(self, *args, **data):
        bind_fields(IConfusionMatrix, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IConfusionMatrix)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IConfusionMatrix, self
        ) == identity(IConfusionMatrix, other)

    def __hash__(self):
        return hash(identity(IConfusionMatrix, self))

    def __post_init__(self):
        counts = (self.true_positive, self.false_positive, self.false_negative)
        if self.true_negative is not None:
            counts += (self.true_negative,)
        if any((type(n) is not int or n < 0 for n in counts)):
            raise ValueError("Expected nonnegative integer counts")
