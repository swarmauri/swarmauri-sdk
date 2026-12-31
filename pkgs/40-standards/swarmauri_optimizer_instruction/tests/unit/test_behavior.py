import pytest
from swarmauri_optimizer_instruction import InstructionOptimizer


@pytest.mark.unit
def test_behavior():
    p = InstructionOptimizer()
    assert p.propose("A", ["B"]) == ("A\nB", "B\nA")
    assert (
        p.evaluate({"a": [1, 2], "b": [2, 1], "c": [1, 2]}, incumbent="a")
        == "a"
    )
    assert (
        p.evaluate(
            {"a": [1, 2], "b": [2, 3]},
            incumbent="a",
            eligible={"a": True, "b": False},
        )
        == "a"
    )
    with pytest.raises(ValueError):
        p.propose(" ", [])


@pytest.mark.unit
def test_directed():
    opt = InstructionOptimizer()
    failures = ["x", "y", "y"]
    edits = {"x": ["Keep facts."], "y": ["Keep bounds."]}
    first = opt.directed("A", failures, edits)
    assert first == (
        "y",
        "Keep bounds.",
        ("A\nKeep bounds.", "Keep bounds.\nA"),
    )
    assert opt.directed("A", failures, edits, attempted=[first[1]])[0] == "x"
    assert opt.directed("A", [], edits) is None
    with pytest.raises(ValueError):
        opt.directed("A", ["other"], edits)


@pytest.mark.unit
def test_abstract():
    opt = InstructionOptimizer()
    rules = {"x": "Preserve order.", "y": "Keep polarity."}
    evidence = [{"x": 2}, {"y": 4}, {"x": 2}]
    plan = opt.abstract("Edit.", evidence, rules)
    assert plan["labels"] == ["x"]
    assert plan["support"] == {"x": 2, "y": 1}
    assert plan["variants"] == list(opt.propose("Edit.", [rules["x"]]))
    used = []
    while plan:
        assert plan["id"] not in used
        used.append(plan["id"])
        plan = opt.abstract("Edit.", evidence, rules, attempted=used)
    assert len(used) == 5
    for bad in ({"x": True}, {"x": 0}, {"z": 3}):
        with pytest.raises(ValueError):
            opt.abstract("Edit.", [bad], rules)
