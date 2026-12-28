from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.measurements.types import IConfusionMatrix


@ComponentBase.register_model()
class ConfusionMatrixBase(IConfusionMatrix, ComponentBase):
    """Validated immutable ConfusionMatrix value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ConfusionMatrixBase"] = "ConfusionMatrixBase"
    resource: Literal["ConfusionMatrix"] = ResourceTypes.CONFUSION_MATRIX.value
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
