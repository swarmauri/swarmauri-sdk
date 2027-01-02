import pytest
from swarmauri_evaluator_channel_binding import ChannelBindingEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,name,label",
    [
        ("Ana sent maps to Leo via email.", "email", "preserved"),
        ("Ana sent maps to Leo by e-mail.", "email", "preserved"),
        ("Ana sent maps to Leo by email.", "mail", "omitted"),
        ("Ana sent maps to Leo privately.", "privately", "preserved"),
        ("Ana sent maps to Leo, not by mail.", "mail", "contradicted"),
        (
            "Ana sent maps to Leo by mail instead of by courier.",
            "courier",
            "contradicted",
        ),
        (
            "Ana sent maps to Leo. Ana sent files to Leo by mail.",
            "mail",
            "omitted",
        ),
        (
            "Ana sent maps to Leo and Bea gave keys to Kim by mail.",
            "mail",
            "omitted",
        ),
        ("Leo sent maps to Ana by mail.", "mail", "omitted"),
        ("Ana must not send maps to Leo by mail.", "mail", "preserved"),
    ],
)
def test_method(s, name, label):
    event = dict(actor="Ana", action="send", theme="maps", recipient="Leo")
    assert (
        ChannelBindingEvaluator().evaluate(s, event=event, channel=name)
        == label
    )
