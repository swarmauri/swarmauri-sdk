import pytest
from swarmauri_evaluator_temporal_binding import TemporalBindingEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "text,label",
    [
        ("Ava pays by Friday.", "preserved"),
        ("By Friday, Ava pays.", "preserved"),
        ("Ava pays after Friday.", "contradicted"),
        ("Ava pays not by Friday.", "contradicted"),
        ("Ava pays by Friday and Ava pays on Friday.", "contradicted"),
        ("Ava pays. Joe pays by Friday.", "omitted"),
        ("Ava pays and Joe pays by Friday.", "omitted"),
        ("Ava pays Friday.", "omitted"),
        ("Ava pays by Fridays.", "omitted"),
    ],
)
def test_binding(text, label):
    assert (
        TemporalBindingEvaluator().evaluate(
            text, anchors=["Ava", "pays"], value="Friday", relation="by"
        )
        == label
    )


def test_anchor():
    with pytest.raises(ValueError):
        TemporalBindingEvaluator().evaluate(
            "", anchors=[], value="noon", relation="by"
        )


@pytest.mark.parametrize(
    "phrase,passed",
    [
        ("Friday", True),
        ("on Friday", True),
        ("before Friday", False),
        ("by Friday", False),
        ("next Friday", False),
        ("not Friday", False),
    ],
)
def test_weekday(phrase, passed):
    verdict = TemporalBindingEvaluator().evaluate(
        "Ava pays " + phrase,
        anchors=["Ava", "pays"],
        relation="on",
        value="Friday",
        allow_bare_weekday=True,
    )
    assert (verdict == "preserved") == passed
