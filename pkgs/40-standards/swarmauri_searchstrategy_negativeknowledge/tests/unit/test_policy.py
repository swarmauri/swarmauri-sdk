import pytest
from swarmauri_policy_negativeknowledge import NegativeKnowledgePolicy
from swarmauri_searchstrategy_negativeknowledge import (
    NegativeKnowledgeSearchStrategy,
)


@pytest.mark.unit
def test_policy():
    policy = NegativeKnowledgePolicy(scope="v1", rejected=frozenset({"bad"}))
    strategy = NegativeKnowledgeSearchStrategy()
    assert list(
        strategy.propose(["bad", "x"], archive=policy, scope="v1")
    ) == ["x"]
    assert list(strategy.propose(["bad"], archive=policy, scope="v2")) == [
        "bad"
    ]
