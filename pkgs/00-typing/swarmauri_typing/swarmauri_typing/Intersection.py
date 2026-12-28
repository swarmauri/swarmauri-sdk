from functools import lru_cache
from typing import Annotated, Union


class IntersectionMetadata:
    """Original operands in subscription order."""

    def __init__(self, classes: tuple[type, ...]):
        self.classes = classes

    def __repr__(self):
        return f"IntersectionMetadata(classes={self.classes!r})"


class Intersection(type):
    """Annotate the union of classes shared by the operands' MROs.

    Intersection[A, B] includes object for ordinary classes. Inspect the
    metadata to recover A and B. For common descendants from a supplied
    candidate pool, use IntersectionFactory.
    """

    def __class_getitem__(cls, classes: type | tuple[type, ...]):
        if not isinstance(classes, tuple):
            classes = (classes,)
        if not classes or not all(isinstance(c, type) for c in classes):
            raise TypeError("Intersection requires one or more classes")

        # Key on the current hierarchies so changes to __bases__ invalidate
        # the result. Bound retention of dynamically generated classes.
        return cls._intersection(tuple(c.__mro__ for c in classes))

    @staticmethod
    @lru_cache(maxsize=64)
    def _intersection(mros):
        classes = tuple(mro[0] for mro in mros)
        # Compute the intersection of all MRO sets.
        common = set(mros[0])
        for mro in mros[1:]:
            common.intersection_update(mro)

        # Order the common classes as they appear in the first class's MRO.
        ordered_common = [c for c in mros[0] if c in common]

        return Annotated[
            Union[tuple(ordered_common)], IntersectionMetadata(classes)
        ]
