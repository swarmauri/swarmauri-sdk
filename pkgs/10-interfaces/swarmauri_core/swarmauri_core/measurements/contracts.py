"""Named signatures with provider-specific units and objectives."""

from .types import (
    BinaryVector,
    RealVector,
    ProbabilityVector,
    EvaluationProfile,
    IObservation,
)
from .arity import IPairwiseMeasurement
from .IMeasurement import IMeasurement
from .arity import INullaryMeasurement, IUnaryMeasurement, IBinaryMeasurement
from abc import abstractmethod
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


class IDatasetMeasurement(IUnaryMeasurement[Dataset, float]):
    @abstractmethod
    def evaluate(self, value: Dataset) -> float: ...


class IJointDistributionMeasurement(
    IUnaryMeasurement[JointDistribution, float]
):
    @abstractmethod
    def evaluate(self, data: JointDistribution) -> float: ...


class ILabelSetMeasurement(
    IBinaryMeasurement[Labels, Labels, IConfusionMatrix]
):
    @abstractmethod
    def evaluate(
        self,
        predicted: Labels,
        expected: Labels,
        universe: Labels | None = None,
    ) -> IConfusionMatrix: ...


class ICostMeasurement(IBinaryMeasurement[float, int, float | None]):
    @abstractmethod
    def evaluate(self, cost: float, outcomes: int) -> float | None: ...


class IIdealMeasurement(
    IBinaryMeasurement[Distribution, VectorDistance | None, float]
):
    @abstractmethod
    def evaluate(
        self, observed: Distribution, metric: VectorDistance | None = None
    ) -> float: ...


class IConfusionMatrixMeasurement(
    IUnaryMeasurement[IConfusionMatrix, float | None]
):
    @abstractmethod
    def evaluate(self, matrix: IConfusionMatrix) -> float | None: ...


class IValueMeasurement(INullaryMeasurement[object]):
    @abstractmethod
    def evaluate(self) -> object: ...


class IRankingMeasurement(IUnaryMeasurement[Rankings, float | None]):
    @abstractmethod
    def evaluate(self, cases: Rankings) -> float | None: ...


class IRevisionRateMeasurement(IUnaryMeasurement[History, float | None]):
    @abstractmethod
    def evaluate(self, history: History) -> float | None: ...


class IRevisionCountMeasurement(IUnaryMeasurement[History, int]):
    @abstractmethod
    def evaluate(self, history: History) -> int: ...


class IHistoryCoverageMeasurement(IUnaryMeasurement[History, float]):
    @abstractmethod
    def evaluate(self, history: History) -> float: ...


class INumericMeasurement(IUnaryMeasurement[Numbers, int | float]):
    @abstractmethod
    def evaluate(self, value: Numbers) -> int | float: ...


class ILengthMeasurement(IUnaryMeasurement[Texts, int | float]):
    @abstractmethod
    def evaluate(self, value: Texts) -> int | float: ...


class IAverageMeasurement(IUnaryMeasurement[Distribution, float | None]):
    @abstractmethod
    def evaluate(self, value: Distribution) -> float | None: ...


class IDeficiencyMeasurement(
    IBinaryMeasurement[Distribution, Distribution | None, float]
):
    @abstractmethod
    def evaluate(
        self, quality: Distribution, weights: Distribution | None = None
    ) -> float: ...


class IPatternMeasurement(IMeasurement):
    @abstractmethod
    def evaluate(
        self, value: DataFrame, *, column: str, pattern: str
    ) -> float: ...


class IRatioMeasurement(IBinaryMeasurement[Distribution, Distribution, float]):
    @abstractmethod
    def evaluate(
        self, numerator: Distribution, denominator: Distribution
    ) -> float: ...


class IQuantityComparisonMeasurement(
    IBinaryMeasurement[float, float, float | None]
):
    @abstractmethod
    def evaluate(self, baseline: float, current: float) -> float | None: ...


class IProbabilityDistributionMeasurement(
    IUnaryMeasurement[Distribution, float]
):
    @abstractmethod
    def evaluate(self, data: Distribution) -> float: ...


class IThroughputMeasurement(IBinaryMeasurement[int, float, float | None]):
    @abstractmethod
    def evaluate(self, outcomes: int, elapsed: float) -> float | None: ...


class IIntegerMeasurement(INullaryMeasurement[int]):
    @abstractmethod
    def evaluate(self) -> int: ...


class IFeaturesMeasurement(
    IBinaryMeasurement[JointDistribution | DataFrame, Labels, float]
):
    @abstractmethod
    def evaluate(
        self, features: JointDistribution | DataFrame, target: Labels
    ) -> float: ...


class ITokenCountMeasurement(IUnaryMeasurement[str, int]):
    @abstractmethod
    def evaluate(self, value: str) -> int: ...


class IFlagsMeasurement(IUnaryMeasurement[Iterable[tuple[bool]], float]):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[bool]]) -> float: ...


class IComparisonMeasurement(
    IUnaryMeasurement[Iterable[tuple[object, object]], float]
):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[object, object]]) -> float: ...


class IAgeMeasurement(IUnaryMeasurement[Iterable[tuple[float, float]], float]):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[float, float]]) -> float: ...


class IFlagPairMeasurement(
    IUnaryMeasurement[Iterable[tuple[bool, bool]], float]
):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[bool, bool]]) -> float: ...


class IBinaryVectorMeasurement(IUnaryMeasurement[BinaryVector, float]):
    @abstractmethod
    def evaluate(self, value: BinaryVector) -> float: ...


class IObservationMeasurement(IUnaryMeasurement[IObservation, float | None]):
    @abstractmethod
    def evaluate(self, value: IObservation) -> float | None: ...


class IEvaluationProfileMeasurement(
    IUnaryMeasurement[EvaluationProfile, float | None]
):
    @abstractmethod
    def evaluate(self, value: EvaluationProfile) -> float | None: ...


class IBinaryVectorComparisonMeasurement(
    IBinaryMeasurement[BinaryVector, BinaryVector, float]
):
    @abstractmethod
    def evaluate(self, left: BinaryVector, right: BinaryVector) -> float: ...


class ISetComparisonMeasurement(
    IBinaryMeasurement[frozenset[str], frozenset[str], float]
):
    @abstractmethod
    def evaluate(
        self, left: frozenset[str], right: frozenset[str]
    ) -> float: ...


class IDistributionComparisonMeasurement(
    IBinaryMeasurement[ProbabilityVector, ProbabilityVector, float]
):
    @abstractmethod
    def evaluate(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> float: ...


class IVectorPairwiseMeasurement(IPairwiseMeasurement[RealVector, float]):
    @abstractmethod
    def evaluate(self, left: RealVector, right: RealVector) -> float: ...


class IDistributionPairwiseMeasurement(
    IPairwiseMeasurement[ProbabilityVector, float]
):
    @abstractmethod
    def evaluate(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> float: ...
