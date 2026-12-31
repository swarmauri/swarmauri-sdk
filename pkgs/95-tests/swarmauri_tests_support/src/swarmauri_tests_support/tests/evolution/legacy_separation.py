"""Legacy wrappers preserve the independent services' outputs."""

import pytest
from swarmauri_core.optimizers import IDecisionOptimizer
from swarmauri_optimizer_constraint_budget import ConstraintBudgetOptimizer
from swarmauri_optimizer_pareto_archive import (
    ParetoArchiveOptimizer,
    ParetoArchive,
)
from swarmauri_optimizer_instruction import (
    InstructionOptimizer,
    propose_edits,
    propose_repairs,
    propose_constraints,
    activate_rules,
    prune_rules,
)
from swarmauri_selector_constraint_budget import select_budget
from swarmauri_selector_pareto_improvement import select_improvement
from swarmauri_archive_pareto import archive_revisions
from swarmauri_mutator_instruction_prepend import PrependMutator

pytestmark = pytest.mark.unit


def test_legacy_classes_are_not_decision_policies():
    for cls in (
        InstructionOptimizer,
        ConstraintBudgetOptimizer,
        ParetoArchiveOptimizer,
    ):
        assert not isinstance(cls(), IDecisionOptimizer)


def test_independent_generation_and_pruning():
    def before(text, edits):
        return propose_edits(text, edits, operators=(PrependMutator(),))

    assert propose_repairs("A", ["x"], {"x": ["B"]}, propose=before) == (
        "x",
        "B",
        ("B\nA",),
    )
    assert propose_constraints("A", [{"x": 1}], {"x": "B"}, propose=before)[
        "variants"
    ] == ["B\nA"]
    assert activate_rules(
        ["a", "b"], signals=["x"], rules={"a": ("x", "A"), "b": ("x", "B")}
    ) == ("B",)
    assert prune_rules(("A", "B"), lambda rules: (int("B" in rules),)) == (
        "B",
    )


def test_selection_and_archive_preserve_non_string_ids():
    scores = {10: (1, 2), 20: (2, 2), 30: (4, 4)}
    options = dict(costs={10: 2, 20: 1, 30: 4}, budget=2, floors=(2, 1))
    assert (
        select_budget(scores, **options)
        == ConstraintBudgetOptimizer().evaluate(scores, **options)
        == 20
    )
    eligible = {10: True, 20: True, 30: False}
    assert (
        select_improvement(scores, incumbent=10, eligible=eligible)
        == InstructionOptimizer().evaluate(
            scores, incumbent=10, eligible=eligible
        )
        == 20
    )
    opts = dict(directions=("max", "min"), eligible=eligible)
    snapshot = archive_revisions(scores, **opts)
    assert isinstance(snapshot, ParetoArchive)
    assert ParetoArchiveOptimizer().evaluate(scores, **opts) == snapshot
    assert snapshot.members == {20: (2, 2)}
    assert snapshot.history == {10: (10,), 20: (20,), 30: (20,)}
