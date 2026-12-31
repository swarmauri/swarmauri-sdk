from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_measurement_dispensable_article_ratio import (
    DispensableArticleRatioMeasurement,
)
from swarmauri_measurement_recoverable_copula_ratio import (
    RecoverableCopulaRatioMeasurement,
)
from swarmauri_measurement_unnecessary_function_word_ratio import (
    UnnecessaryFunctionWordRatioMeasurement,
)
from swarmauri_measurement_syntactic_compression_efficiency import (
    SyntacticCompressionEfficiencyMeasurement,
)
from dataclasses import dataclass


@dataclass(frozen=True)
class SyntaxResult:
    articles: float
    copulas: float
    function_words: float
    efficiency: float


@ComponentBase.register_type(
    StructuredEvaluatorBase, "SyntacticCompressionEvaluator"
)
class SyntacticCompressionEvaluator(StructuredEvaluatorBase):
    """Evaluate reviewed syntax edits and protected wording."""

    type: Literal["SyntacticCompressionEvaluator"] = (
        "SyntacticCompressionEvaluator"
    )

    def evaluate(
        self,
        subject: int,
        *,
        articles=(),
        copulas=(),
        other=(),
        protected=(),
        before: int,
        equivalent: bool,
    ) -> SyntaxResult:
        a, c, o = tuple(articles), tuple(copulas), tuple(other)
        all_ids = a + c + o
        protected = tuple(protected)
        if (
            type(subject) is not int
            or any(
                type(i) is not int or not 0 <= i < subject for i in protected
            )
            or set(protected).intersection(all_ids)
        ):
            raise ValueError("Invalid or conflicting protected token")
        return SyntaxResult(
            DispensableArticleRatioMeasurement().evaluate(a, subject),
            RecoverableCopulaRatioMeasurement().evaluate(c, subject),
            UnnecessaryFunctionWordRatioMeasurement().evaluate(
                all_ids, subject
            ),
            SyntacticCompressionEfficiencyMeasurement().evaluate(
                before, len(all_ids), equivalent=equivalent
            ),
        )
