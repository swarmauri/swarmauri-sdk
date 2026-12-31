import pytest
from swarmauri_evaluator_grammaticality import GrammaticalityEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,ok",
    [
        ("Bridge closes.", True),
        ("Ari send maps.", False),
        ("Ari must send maps.", True),
        ("Ari must sends maps.", False),
        ("Ari sends maps in May by mail.", True),
        ("Ari must send send maps.", False),
        ("Send to.", False),
        ("", False),
    ],
)
def test_grammar(s, ok):
    assert (
        GrammaticalityEvaluator().evaluate(s, actor="Ari", verb="send") == ok
    )


def test_irregular():
    assert not GrammaticalityEvaluator().evaluate(
        "Ari must sent maps.", actor="Ari", verb="send"
    )
