from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_archive_pareto import (
    archive_revisions,
    RevisionHistory as ParetoArchive,
)

__all__ = ["ParetoArchive", "ParetoArchiveOptimizer"]


@ComponentBase.register_type(StructuredEvaluatorBase, "ParetoArchiveOptimizer")
class ParetoArchiveOptimizer(StructuredEvaluatorBase):
    """Compatibility adapter for the revision archive."""

    type: Literal["ParetoArchiveOptimizer"] = "ParetoArchiveOptimizer"

    def evaluate(self, subject, *, directions, eligible=None):
        return archive_revisions(
            subject, directions=directions, eligible=eligible
        )
