import pytest
from swarmauri_evaluator_spatial_binding import SpatialBindingEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,label",
    [
        ("Ana sent maps to Leo at the office.", "preserved"),
        ("At office, Ana sent maps to Leo.", "preserved"),
        ("Maps were sent to Leo by Ana at the office.", "preserved"),
        ("Ana sent maps to Leo from the office.", "contradicted"),
        ("Ana sent maps to Leo, not at the office.", "contradicted"),
        ("Ana sent maps to Leo at offices.", "omitted"),
        (
            "Ana sent maps to Leo. Bea gave files to Leo at the office.",
            "omitted",
        ),
        ("Leo sent maps to Ana at office.", "omitted"),
        (
            "Ana sent maps to Leo at office and "
            "Ana sent maps to Leo from office.",
            "contradicted",
        ),
    ],
)
def test_place(s, label):
    event = dict(actor="Ana", action="send", theme="maps", recipient="Leo")
    assert (
        SpatialBindingEvaluator().evaluate(s, event=event, place="office")
        == label
    )


def test_space():
    with pytest.raises(ValueError):
        SpatialBindingEvaluator().evaluate("x", event={}, place=" ")
