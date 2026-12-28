"""Build annotations from candidates satisfying every supplied base class."""

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Annotated, Never, Union


@dataclass(frozen=True)
class IntersectionFactoryMetadata:
    """Keep constraints for refreshing the candidate set."""

    classes: tuple[type, ...]

    def matches(self, candidates: Iterable[type]) -> tuple[type, ...]:
        """Return distinct common descendants in registration order."""
        return tuple(
            candidate
            for candidate in dict.fromkeys(candidates)
            if all(issubclass(candidate, base) for base in self.classes)
        )


class IntersectionFactory:
    """Select common descendants from a caller-provided pool of classes."""

    def __init__(
        self,
        bound: Callable[[], Iterable[type]],
        metadata: type[
            IntersectionFactoryMetadata
        ] = IntersectionFactoryMetadata,
    ) -> None:
        self._bound = bound
        self._metadata = metadata

    def __getitem__(self, classes: type | tuple[type, ...]):
        """Annotate the union of matches, or Never if empty."""
        constraints = classes if isinstance(classes, tuple) else (classes,)
        if not constraints or not all(
            isinstance(base, type) for base in constraints
        ):
            raise TypeError(
                "Intersection constraints must be one or more classes"
            )
        metadata = self._metadata(constraints)
        matches = metadata.matches(self._bound())
        return Annotated[Union[matches] if matches else Never, metadata]
