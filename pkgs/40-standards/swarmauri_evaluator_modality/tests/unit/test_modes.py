import pytest
from swarmauri_evaluator_modality import ModalityEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,mode",
    [
        ("Ann may send it in May.", "may"),
        ("Ann must send it by May.", "must"),
        ("Ann must not send it.", "must not"),
        ("Ann need not send it.", "optional"),
        ("Ann is not required to attend.", "optional"),
        ("Ann sent it.", "fact"),
        ("Ann may attend or must return it.", "mixed"),
        ("Ann will attend.", "future"),
        ("Ann might attend.", "uncertain"),
        ("Ann may not attend.", "must not"),
    ],
)
def test_mode(s, mode):
    e = ModalityEvaluator()
    assert e.classify(s) == mode
    assert e.evaluate(s, expected="must") == (mode == "must")


def test_invalid():
    with pytest.raises(ValueError):
        ModalityEvaluator().evaluate("x", expected="bad")
