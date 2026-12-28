"""Resolve concrete record constructors without importing implementation packages."""

from functools import cache
from importlib.metadata import entry_points
from typing import TypeVar

T = TypeVar("T")


@cache
def record_factory(base: type[T], group: str) -> type[T]:
    """Load the unique registered default for this record family."""
    name = base.__name__.removesuffix("Base")
    matches = tuple(entry_points(group=group, name=name))
    if len(matches) != 1:
        raise LookupError(
            f"Expected one installed {group}:{name} record provider, found {len(matches)}"
        )
    factory = matches[0].load()
    if (
        not isinstance(factory, type)
        or factory.__bases__ != (base,)
        or factory.__name__ != name
    ):
        raise TypeError(
            f"Invalid {group}:{name} record provider for {base.__name__}"
        )
    return factory
