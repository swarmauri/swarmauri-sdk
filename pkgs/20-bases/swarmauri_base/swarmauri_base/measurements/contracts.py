"""Typed measurements with provenance and undefined status."""

from swarmauri_base._record_factory import record_factory
from swarmauri_base.measurements.MeasurementResultBase import (
    MeasurementResultBase,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.measurements.types import (
    BinaryVector,
    RealVector,
    ProbabilityVector,
    EvaluationProfile,
    IObservation,
)
from .MeasurementBase import MeasurementBase
from .FractionMeasurementBase import FractionMeasurementBase
from swarmauri_core.measurements import contracts
from swarmauri_core.measurements.types import IMeasurementResult
from collections.abc import Iterable
from swarmauri_core.measurements.types import (
    IConfusionMatrix,
    DataFrame,
    Dataset,
    Distribution,
    History,
    JointDistribution,
    Labels,
    Numbers,
    Rankings,
    Texts,
    VectorDistance,
)


@ComponentBase.register_model()
class DatasetMeasurementBase(MeasurementBase, contracts.IDatasetMeasurement):
    def measure(self, value: Dataset) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class JointDistributionMeasurementBase(
    MeasurementBase, contracts.IJointDistributionMeasurement
):
    def measure(self, data: JointDistribution) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class LabelSetMeasurementBase(MeasurementBase, contracts.ILabelSetMeasurement):
    def measure(
        self,
        predicted: Labels,
        expected: Labels,
        universe: Labels | None = None,
    ) -> IMeasurementResult[IConfusionMatrix]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(
            self.evaluate(predicted, expected, universe),
            self.unit,
            type(self).__name__,
        )


@ComponentBase.register_model()
class CostMeasurementBase(MeasurementBase, contracts.ICostMeasurement):
    def measure(
        self, cost: float, outcomes: int
    ) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(cost, outcomes), self.unit, type(self).__name__)


@ComponentBase.register_model()
class IdealMeasurementBase(MeasurementBase, contracts.IIdealMeasurement):
    def measure(
        self, observed: Distribution, metric: VectorDistance | None = None
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(observed, metric), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ConfusionMatrixMeasurementBase(
    MeasurementBase, contracts.IConfusionMatrixMeasurement
):
    def measure(
        self, matrix: IConfusionMatrix
    ) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(matrix), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ValueMeasurementBase(MeasurementBase, contracts.IValueMeasurement):
    def measure(self) -> IMeasurementResult[object]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(), self.unit, type(self).__name__)


@ComponentBase.register_model()
class RankingMeasurementBase(MeasurementBase, contracts.IRankingMeasurement):
    def measure(self, cases: Rankings) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(cases), self.unit, type(self).__name__)


@ComponentBase.register_model()
class RevisionRateMeasurementBase(
    MeasurementBase, contracts.IRevisionRateMeasurement
):
    def measure(self, history: History) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(history), self.unit, type(self).__name__)


@ComponentBase.register_model()
class RevisionCountMeasurementBase(
    MeasurementBase, contracts.IRevisionCountMeasurement
):
    def measure(self, history: History) -> IMeasurementResult[int]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(history), self.unit, type(self).__name__)


@ComponentBase.register_model()
class HistoryCoverageMeasurementBase(
    MeasurementBase, contracts.IHistoryCoverageMeasurement
):
    def measure(self, history: History) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(history), self.unit, type(self).__name__)


@ComponentBase.register_model()
class NumericMeasurementBase(MeasurementBase, contracts.INumericMeasurement):
    def measure(self, value: Numbers) -> IMeasurementResult[int | float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class LengthMeasurementBase(MeasurementBase, contracts.ILengthMeasurement):
    def measure(self, value: Texts) -> IMeasurementResult[int | float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class AverageMeasurementBase(MeasurementBase, contracts.IAverageMeasurement):
    def measure(self, value: Distribution) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class DeficiencyMeasurementBase(
    MeasurementBase, contracts.IDeficiencyMeasurement
):
    def measure(
        self, quality: Distribution, weights: Distribution | None = None
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(quality, weights), self.unit, type(self).__name__)


@ComponentBase.register_model()
class PatternMeasurementBase(MeasurementBase, contracts.IPatternMeasurement):
    def measure(
        self, value: DataFrame, *, column: str, pattern: str
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(
            self.evaluate(value, column=column, pattern=pattern),
            self.unit,
            type(self).__name__,
        )


@ComponentBase.register_model()
class RatioMeasurementBase(MeasurementBase, contracts.IRatioMeasurement):
    def measure(
        self, numerator: Distribution, denominator: Distribution
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(
            self.evaluate(numerator, denominator),
            self.unit,
            type(self).__name__,
        )


@ComponentBase.register_model()
class QuantityComparisonMeasurementBase(
    MeasurementBase, contracts.IQuantityComparisonMeasurement
):
    def measure(
        self, baseline: float, current: float
    ) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(baseline, current), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ProbabilityDistributionMeasurementBase(
    MeasurementBase, contracts.IProbabilityDistributionMeasurement
):
    def measure(self, data: Distribution) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ThroughputMeasurementBase(
    MeasurementBase, contracts.IThroughputMeasurement
):
    def measure(
        self, outcomes: int, elapsed: float
    ) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(outcomes, elapsed), self.unit, type(self).__name__)


@ComponentBase.register_model()
class IntegerMeasurementBase(MeasurementBase, contracts.IIntegerMeasurement):
    def measure(self) -> IMeasurementResult[int]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(), self.unit, type(self).__name__)


@ComponentBase.register_model()
class FeaturesMeasurementBase(MeasurementBase, contracts.IFeaturesMeasurement):
    def measure(
        self, features: JointDistribution | DataFrame, target: Labels
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(features, target), self.unit, type(self).__name__)


@ComponentBase.register_model()
class TokenCountMeasurementBase(
    MeasurementBase, contracts.ITokenCountMeasurement
):
    def measure(self, value: str) -> IMeasurementResult[int]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class FlagsMeasurementBase(
    FractionMeasurementBase, contracts.IFlagsMeasurement
):
    def evaluate(self, data: Iterable[tuple[bool]]) -> float:
        return self.calculate(data)

    def measure(
        self, data: Iterable[tuple[bool]]
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ComparisonMeasurementBase(
    FractionMeasurementBase, contracts.IComparisonMeasurement
):
    def evaluate(self, data: Iterable[tuple[object, object]]) -> float:
        return self.calculate(data)

    def measure(
        self, data: Iterable[tuple[object, object]]
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class AgeMeasurementBase(FractionMeasurementBase, contracts.IAgeMeasurement):
    def evaluate(self, data: Iterable[tuple[float, float]]) -> float:
        return self.calculate(data)

    def measure(
        self, data: Iterable[tuple[float, float]]
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class FlagPairMeasurementBase(
    FractionMeasurementBase, contracts.IFlagPairMeasurement
):
    def evaluate(self, data: Iterable[tuple[bool, bool]]) -> float:
        return self.calculate(data)

    def measure(
        self, data: Iterable[tuple[bool, bool]]
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(data), self.unit, type(self).__name__)


@ComponentBase.register_model()
class BinaryVectorMeasurementBase(
    MeasurementBase, contracts.IBinaryVectorMeasurement
):
    def measure(self, value: BinaryVector) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class ObservationMeasurementBase(
    MeasurementBase, contracts.IObservationMeasurement
):
    def measure(self, value: IObservation) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class EvaluationProfileMeasurementBase(
    MeasurementBase, contracts.IEvaluationProfileMeasurement
):
    def measure(
        self, value: EvaluationProfile
    ) -> IMeasurementResult[float | None]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(value), self.unit, type(self).__name__)


@ComponentBase.register_model()
class BinaryVectorComparisonMeasurementBase(
    MeasurementBase, contracts.IBinaryVectorComparisonMeasurement
):
    def measure(
        self, left: BinaryVector, right: BinaryVector
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(left, right), self.unit, type(self).__name__)


@ComponentBase.register_model()
class SetComparisonMeasurementBase(
    MeasurementBase, contracts.ISetComparisonMeasurement
):
    def measure(
        self, left: frozenset[str], right: frozenset[str]
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(left, right), self.unit, type(self).__name__)


@ComponentBase.register_model()
class DistributionComparisonMeasurementBase(
    MeasurementBase, contracts.IDistributionComparisonMeasurement
):
    def measure(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(left, right), self.unit, type(self).__name__)


@ComponentBase.register_model()
class VectorPairwiseMeasurementBase(
    MeasurementBase, contracts.IVectorPairwiseMeasurement
):
    def measure(
        self, left: RealVector, right: RealVector
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(left, right), self.unit, type(self).__name__)

    def evaluate_many(
        self, xs: Iterable[RealVector], ys: Iterable[RealVector]
    ) -> list[list[float]]:
        columns = tuple(ys)
        return [[self.evaluate(x, y) for y in columns] for x in xs]


@ComponentBase.register_model()
class DistributionPairwiseMeasurementBase(
    MeasurementBase, contracts.IDistributionPairwiseMeasurement
):
    def measure(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> IMeasurementResult[float]:
        return record_factory(
            MeasurementResultBase, "swarmauri.measurement_results"
        )(self.evaluate(left, right), self.unit, type(self).__name__)

    def evaluate_many(
        self, xs: Iterable[ProbabilityVector], ys: Iterable[ProbabilityVector]
    ) -> list[list[float]]:
        columns = tuple(ys)
        return [[self.evaluate(x, y) for y in columns] for x in xs]
