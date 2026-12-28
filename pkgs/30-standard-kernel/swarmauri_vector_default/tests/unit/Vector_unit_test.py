import numpy as np
import pytest
from pydantic import ValidationError

from swarmauri_vector_default import Vector


@pytest.mark.unit
def test_ubc_resource():
    vector = Vector(value=[1, 2])
    assert vector.resource == "Vector"


@pytest.mark.unit
def test_ubc_type():
    vector = Vector(value=[1, 2])
    assert vector.type == "Vector"


@pytest.mark.unit
def test_serialization():
    vector = Vector(value=[1, 2])
    assert vector.id == Vector.model_validate_json(vector.model_dump_json()).id


@pytest.mark.unit
def test_value():
    vector = Vector(value=[1, 2])
    assert vector.value == [1, 2]


@pytest.mark.unit
def test_shape():
    vector = Vector(value=[1, 2])
    assert vector.shape == (2,)


@pytest.mark.unit
@pytest.mark.parametrize(
    "coordinates",
    [
        [2**53, 2**53 + 1],
        [2**53 + 1, 0.25],
        [-(2**53 + 1), 0.0],
        [-1, 2**63 + 1],
        [2**100 + 1, 0.5],
        [np.int64(2**53 + 1), np.uint64(2**63 + 1)],
    ],
)
def test_integer_precision_through_json_and_numpy(coordinates):
    expected = [
        int(x) if isinstance(x, np.integer) else x for x in coordinates
    ]
    vector = Vector(value=coordinates)
    restored = Vector.model_validate_json(vector.model_dump_json())
    for instance in (vector, restored):
        assert instance.value == expected
        assert type(instance.value[0]) is int
        assert instance.to_numpy().tolist() == expected


@pytest.mark.unit
def test_numpy_uses_numeric_dtype_when_lossless():
    assert Vector(value=[1, 2]).to_numpy().dtype.kind == "i"
    assert Vector(value=[1, 0.25]).to_numpy().dtype.kind == "f"
    assert Vector(value=[2**53 + 1, 0.25]).to_numpy().dtype.kind == "O"


@pytest.mark.unit
@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -float("inf")])
def test_nonfinite_coordinates(bad):
    with pytest.raises(ValidationError):
        Vector(value=[0, bad])
    with pytest.raises(ValidationError):
        Vector.model_validate_json('{"value":["' + str(bad) + '"]}')
    vector = Vector(value=[0])
    with pytest.raises(ValidationError):
        vector.value = [bad]
    assert vector.value == [0]


@pytest.mark.unit
def test_dot_avoids_fixed_width_overflow():
    vector = Vector(value=[2**32])
    assert vector.dot(vector) == 2**64
