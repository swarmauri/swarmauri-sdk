from pydantic import BaseModel, Field
from swarmauri_core.conversations.IMaxSize import IMaxSize


class ConversationMaxSizeMixin(IMaxSize, BaseModel):
    """Require room for at least one pair of messages."""

    max_size: int = Field(default=2, gt=1)

    def get_max_size(self) -> int:
        return self.max_size
