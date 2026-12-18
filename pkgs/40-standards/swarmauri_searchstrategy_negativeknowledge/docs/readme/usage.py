from swarmauri_searchstrategy_negativeknowledge import (
    NegativeKnowledgeSearchStrategy,
)
from swarmauri_knowledgearchive_negative import NegativeKnowledgeArchive

a = NegativeKnowledgeArchive(scope="v1")
a.record("1", "failure")
print(
    list(
        NegativeKnowledgeSearchStrategy().propose(
            [1, 2], archive=a, scope="v2"
        )
    )
)
