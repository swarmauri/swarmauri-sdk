from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_selector_pareto_improvement import select_improvement
from .proposals import propose_edits, propose_repairs, propose_constraints
from .activation import activate_rules
from .pruning import prune_rules


@ComponentBase.register_type(StructuredEvaluatorBase, "InstructionOptimizer")
class InstructionOptimizer(StructuredEvaluatorBase):
    """Compatibility adapter for instruction helpers and selection."""

    type: Literal["InstructionOptimizer"] = "InstructionOptimizer"

    def propose(self, incumbent: str, edits):
        return propose_edits(incumbent, edits)

    def evaluate(self, subject, *, incumbent, eligible=None):
        return select_improvement(
            subject, incumbent=incumbent, eligible=eligible
        )

    def directed(self, incumbent, failures, remedies, *, attempted=()):
        return propose_repairs(
            incumbent,
            failures,
            remedies,
            attempted=attempted,
            propose=self.propose,
        )

    def abstract(self, incumbent, evidence, constraints, *, attempted=()):
        return propose_constraints(
            incumbent,
            evidence,
            constraints,
            attempted=attempted,
            propose=self.propose,
        )

    def activate(self, policy, *, signals, rules, limit=None):
        return activate_rules(
            policy, signals=signals, rules=rules, limit=limit
        )

    def prune(self, policy, score, *, exposed=None):
        return prune_rules(policy, score, exposed=exposed)
