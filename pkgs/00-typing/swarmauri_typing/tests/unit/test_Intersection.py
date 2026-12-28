from typing import Annotated, Union, get_args, get_origin

import timeit
import pytest

from swarmauri_typing.Intersection import Intersection, IntersectionMetadata


# Test classes
class A:
    pass


class B(A):
    pass


class C:
    pass


class D(B, C):
    pass


def test_intersection_single_class():
    """Test Intersection with a single class"""
    result = Intersection[A]

    # Check that result is an Annotated type
    assert get_origin(result) == Annotated

    args = get_args(result)
    # First argument should be Union of A and object
    assert args[0] == Union[A, object]

    # Verify metadata
    assert isinstance(args[1], IntersectionMetadata)
    assert args[1].classes == (A,)


def test_intersection_compatible_classes():
    """Test Intersection with classes that have common ancestors"""
    result = Intersection[B, D]

    assert get_origin(result) == Annotated

    args = get_args(result)
    # B and D share B, A, and object in their MROs
    assert args[0] == Union[B, A, object]

    # Verify metadata
    assert isinstance(args[1], IntersectionMetadata)
    assert args[1].classes == (B, D)


def test_intersection_disjoint_classes():
    """Test Intersection with classes that only share object as ancestor"""
    result = Intersection[A, C]

    assert get_origin(result) == Annotated

    args = get_args(result)
    # Only object is common
    assert args[0] == Union[object]

    # Verify metadata
    assert isinstance(args[1], IntersectionMetadata)
    assert args[1].classes == (A, C)


def test_intersection_multi_inheritance():
    """Test with a class that has multiple inheritance"""
    result = Intersection[B, C, D]

    assert get_origin(result) == Annotated

    args = get_args(result)
    # Since D inherits from both B and C, the only common class among all three
    # would be object
    # The ordering follows B's MRO
    assert args[0] == Union[object]

    # Verify metadata
    assert isinstance(args[1], IntersectionMetadata)
    assert args[1].classes == (B, C, D)


@pytest.mark.perf
def test_intersection_performance_happy_path():
    """Ensure happy path intersection performs efficiently"""
    # Repeat the same workload to isolate runner scheduling noise.
    duration = min(
        timeit.repeat(lambda: Intersection[B, D], number=1000, repeat=5)
    )
    assert duration < 0.05


@pytest.mark.perf
def test_intersection_performance_worst_case():
    """Ensure worst-case intersection performs within bounds"""
    # Repeat the same workload to isolate runner scheduling noise.
    duration = min(
        timeit.repeat(lambda: Intersection[A, C], number=1000, repeat=5)
    )
    assert duration < 0.05


def test_intersection_tracks_changes_in_base_classes():
    class Dynamic(B):
        pass

    assert get_args(Intersection[Dynamic, B])[0] == Union[B, A, object]
    Dynamic.__bases__ = (C,)
    result = get_args(Intersection[Dynamic, B])
    assert result[0] is object
    assert result[1].classes == (Dynamic, B)


@pytest.mark.parametrize("invalid", [(), 42, (A, None)])
def test_intersection_requires_classes(invalid):
    with pytest.raises(TypeError, match="one or more classes"):
        Intersection[invalid]
