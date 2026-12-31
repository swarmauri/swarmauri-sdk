import pytest
from swarmauri_evaluator_relation_binding import RelationBindingEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,ok",
    [
        ("Freight included, customs excluded.", True),
        ("Freight covered. No customs cost.", False),
        ("Customs included, freight excluded.", False),
        ("Freight included.", False),
        ("Freight included, customs excluded. Customs free.", False),
    ],
)
def test_exclusion(s, ok):
    assert (
        RelationBindingEvaluator()
        .evaluate(s, kind="coverage", included="freight", excluded="customs")
        .passed
        == ok
    )


@pytest.mark.parametrize(
    "s,ok",
    [
        ("Raj must send maps to Ella.", True),
        ("Maps must be sent to Ella by Raj.", True),
        ("Ella must send maps to Raj.", False),
        ("Raj must not send maps to Ella.", False),
        ("Raj may send maps to Ella.", False),
        ("Raj must send keys to Ella.", False),
    ],
)
def test_role(s, ok):
    assert (
        RelationBindingEvaluator()
        .evaluate(
            s,
            kind="transfer",
            actor="Raj",
            action="send",
            theme="maps",
            recipient="Ella",
            modality="must",
        )
        .passed
        == ok
    )


def test_double_negative():
    assert (
        not RelationBindingEvaluator()
        .evaluate(
            "Freight included, customs not excluded.",
            kind="coverage",
            included="freight",
            excluded="customs",
        )
        .passed
    )
