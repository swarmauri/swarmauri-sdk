import pytest
from swarmauri_optimizer_instruction import InstructionOptimizer

pytestmark = pytest.mark.unit


def test_restart():
    def score(p):
        return (int("a" in p or "b" not in p), int("c" in p))

    e = InstructionOptimizer()
    assert e.prune(["a", "b", "c"], score) == ("c",)
    with pytest.raises(ValueError):
        e.prune(["a"], lambda p: (float("nan"),))
    with pytest.raises(ValueError):
        e.prune(["a"], lambda p: (1,) * (1 + len(p)))


def test_activation():
    rules = {"a": ("X", "first"), "b": ("Y", "second"), "c": ("X", "third")}
    e = InstructionOptimizer()
    assert e.activate(list(rules), signals={"X"}, rules=rules) == ("third",)
    assert e.activate(
        list(rules), signals={"X", "Y"}, rules=rules, limit=1
    ) == ("third",)
    with pytest.raises(ValueError):
        e.activate(["d"], signals=set(), rules=rules)


def test_protect_unexposed():
    assert InstructionOptimizer().prune(
        ("unseen", "active"),
        lambda p: (1,),
        exposed=lambda old, new: "unseen" in new,
    ) == ("unseen",)
