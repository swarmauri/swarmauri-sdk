from abc import ABC, abstractmethod


class IParameter(ABC):
    """
    A named input to a tool.
    """

    name: str
    description: str
    required: bool
    input_type: str | list[str]

    @abstractmethod
    def get_name(self) -> str:
        pass
