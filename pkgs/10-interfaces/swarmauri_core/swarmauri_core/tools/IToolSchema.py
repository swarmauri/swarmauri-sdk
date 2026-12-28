from abc import ABC, abstractmethod
from typing import Any


class IToolSchema(ABC):
    @abstractmethod
    def get_input_schema(self) -> dict[str, Any]:
        pass

    @abstractmethod
    def get_output_schema(self) -> dict[str, Any] | None:
        pass
