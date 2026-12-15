"""Common descendants must satisfy every class constraint."""

from typing import Never, get_args

import pytest

from swarmauri_typing import IntersectionFactory, IntersectionFactoryMetadata


@pytest.mark.unit
def test_common_descendants():
    class A: ...

    class B: ...

    class Both(A, B): ...

    class Child(Both): ...

    candidates = [A, B]
    factory = IntersectionFactory(lambda: candidates)
    assert get_args(factory[A, B])[0] is Never
    candidates.extend([Both, Child, Both])
    union, metadata = get_args(factory[A, B])
    assert get_args(union) == (Both, Child)
    assert metadata == IntersectionFactoryMetadata((A, B))
    assert get_args(factory[Child])[0] is Child
    with pytest.raises(TypeError):
        factory[A, "B"]
