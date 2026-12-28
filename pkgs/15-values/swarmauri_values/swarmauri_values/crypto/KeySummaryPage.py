"""Return a page of key summaries with an optional cursor."""

from typing import Self
from pydantic import ConfigDict
from swarmauri_core.crypto import IKeySummaryPage
from .KeySummary import KeySummary
from pydantic import BaseModel
from swarmauri_values._record_fields import bind_fields, identity


class KeySummaryPage(IKeySummaryPage, BaseModel):
    """Return a page of key summaries with an optional cursor."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    items: tuple[KeySummary, ...]
    next_cursor: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IKeySummaryPage, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "items": tuple(item.to_payload() for item in self.items),
            "next_cursor": self.next_cursor,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IKeySummaryPage, self
        ) == identity(IKeySummaryPage, other)

    def __hash__(self):
        return hash(identity(IKeySummaryPage, self))
