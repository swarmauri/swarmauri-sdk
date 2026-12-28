"""A snapshot of the messages and rolling summary at planning time."""

from typing import Literal, Self
from swarmauri_core.messages.IMessage import IMessage
from pydantic import ConfigDict
from swarmauri_core.conversations import ICompactionPlan
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class CompactionPlanBase(ICompactionPlan, ComponentBase):
    """A snapshot of the messages and rolling summary at planning time."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CompactionPlanBase"] = "CompactionPlanBase"
    resource: Literal["CompactionPlan"] = ResourceTypes.COMPACTION_PLAN.value
    messages: tuple[IMessage, ...]
    previous_summary: str | None
    start: int
    stop: int

    def __init__(self, *args, **data):
        bind_fields(ICompactionPlan, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "messages": self.messages,
            "previous_summary": self.previous_summary,
            "start": self.start,
            "stop": self.stop,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICompactionPlan, self
        ) == identity(ICompactionPlan, other)

    def __hash__(self):
        return hash(identity(ICompactionPlan, self))

    @property
    def older_messages(self) -> tuple[IMessage, ...]:
        return self.messages[self.start : self.stop]
