"""Read-only view of a named domain value."""

from typing import Protocol, TypeVar

Name = TypeVar("Name", bound=str, covariant=True)
Value = TypeVar("Value", covariant=True)


class IEnumValue(Protocol[Name, Value]):
    """Names and wire values available without a runtime enum dependency."""

    @property
    def name(self) -> Name: ...

    @property
    def value(self) -> Value: ...
