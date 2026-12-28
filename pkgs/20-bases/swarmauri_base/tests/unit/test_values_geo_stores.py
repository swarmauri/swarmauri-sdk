"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import geo_stores as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoBounds, GeoHit, GeoPoint, GeoRecord

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        ("GeoPoint", "swarmauri.geo_points", GeoPoint(10, 180)),
        ("GeoBounds", "swarmauri.geo_bounds", GeoBounds(-20, 170, 20, -170)),
        (
            "GeoRecord",
            "swarmauri.geo_records",
            GeoRecord("station", GeoPoint(10, 180)),
        ),
        (
            "GeoHit",
            "swarmauri.geo_hits",
            GeoHit(GeoRecord("station", GeoPoint(10, 180)), 0.0),
        ),
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    leaf = type(item)
    assert isinstance(item, contract)
    assert not issubclass(leaf, ComponentBase)
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    payload = item.to_payload()
    assert set(payload) == set(contract.__annotations__)
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"


def test_coordinate_normalization():
    assert GeoPoint(90, 50) == GeoPoint(90, 0)
    assert GeoPoint(0, 180) == GeoPoint(0, -180)
    assert GeoBounds(-5, 170, 5, -170).contains(GeoPoint(0, 179))
    with pytest.raises(ValueError):
        GeoPoint(float("nan"), 1)
