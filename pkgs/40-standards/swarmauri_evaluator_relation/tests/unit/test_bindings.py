import pytest
from swarmauri_evaluator_relation import Relation, RelationEvaluator

pytestmark = pytest.mark.unit


def test_direction_and_polarity():
    a = Relation("A", "paid", "B")
    b = Relation("B", "paid", "A")
    e = RelationEvaluator()
    assert e.evaluate([a, b], required=[a, b]).passed
    assert e.evaluate([b], required=[a], asymmetric=["paid"]).contradicted
    assert e.evaluate(
        [a, Relation("A", "paid", "B", False)], required=[a]
    ).contradicted
    assert e.evaluate([a, b], required=[a]).unsupported
    assert e.evaluate([a, b], required=[a], strict=False).passed


def test_bindings():
    e = RelationEvaluator()
    a = Relation("A", "paid", "B", True, (("unit", "USD"), ("amount", "50")))
    assert e.evaluate([Relation("A", "paid", "B")], required=[a]).omitted
    assert e.evaluate(
        [Relation("A", "paid", "B", True, (("amount", "5"),))], required=[a]
    ).contradicted
    b = Relation("A", "paid", "B", True, (("amount", "75"),))
    assert e.evaluate([a, b], required=[a, b]).passed
    with pytest.raises(ValueError):
        Relation("A", "paid", "B", True, (("unit", "USD"), ("unit", "JPY")))
    with pytest.raises(ValueError):
        e.evaluate([], required=[])
