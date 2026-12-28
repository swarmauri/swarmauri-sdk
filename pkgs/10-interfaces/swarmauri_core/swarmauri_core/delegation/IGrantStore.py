"""IGrantStore contract."""

from abc import ABC, abstractmethod

from .IGrant import IGrant


class IGrantStore(ABC):
    """Define the interchangeable GrantStore contract."""

    @abstractmethod
    def create(self, grant: IGrant) -> None: ...

    @abstractmethod
    def load(self, grant_id: str) -> IGrant: ...

    @abstractmethod
    def save(self, grant: IGrant) -> IGrant: ...
