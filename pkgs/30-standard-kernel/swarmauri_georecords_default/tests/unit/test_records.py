"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import geo_stores as contracts
from swarmauri_base import geo_stores as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_georecords_default import GeoPoint, GeoBounds, GeoRecord, GeoHit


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
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_georecords_default"
    ).entry_points.select(group=group, name=name)
    assert entry.load() is leaf
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    assert item.resource == item.type == name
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
