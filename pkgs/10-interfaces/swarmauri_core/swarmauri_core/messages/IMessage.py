from abc import ABC, abstractmethod


class IMessage(ABC):
    """A message with a role and textual or structured content."""

    content: str | list[dict]
    role: str

    @abstractmethod
    def get_content(self) -> str | list[dict]:
        pass
