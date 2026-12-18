"""Named invocation contracts. Units and optimization goals remain provider-specific."""

from abc import ABC, abstractmethod
from collections.abc import Iterable
from swarmauri_core.measurements.types import (
    ConfusionMatrix,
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


class IDatasetMeasurement(ABC):
    @abstractmethod
    def evaluate(self, value: Dataset) -> float: ...


class IJointDistributionMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: JointDistribution) -> float: ...


class ILabelSetMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self,
        predicted: Labels,
        expected: Labels,
        universe: Labels | None = None,
    ) -> ConfusionMatrix: ...


class ICostMeasurement(ABC):
    @abstractmethod
    def evaluate(self, cost: float, outcomes: int) -> float | None: ...


class IIdealMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self, observed: Distribution, metric: VectorDistance | None = None
    ) -> float: ...


class IConfusionMatrixMeasurement(ABC):
    @abstractmethod
    def evaluate(self, matrix: ConfusionMatrix) -> float | None: ...


class IValueMeasurement(ABC):
    @abstractmethod
    def evaluate(self) -> object: ...


class IRankingMeasurement(ABC):
    @abstractmethod
    def evaluate(self, cases: Rankings) -> float | None: ...


class IRevisionRateMeasurement(ABC):
    @abstractmethod
    def evaluate(self, history: History) -> float | None: ...


class IRevisionCountMeasurement(ABC):
    @abstractmethod
    def evaluate(self, history: History) -> int: ...


class IHistoryCoverageMeasurement(ABC):
    @abstractmethod
    def evaluate(self, history: History) -> float: ...


class INumericMeasurement(ABC):
    @abstractmethod
    def evaluate(self, value: Numbers) -> int | float: ...


class ILengthMeasurement(ABC):
    @abstractmethod
    def evaluate(self, value: Texts) -> int | float: ...


class IAverageMeasurement(ABC):
    @abstractmethod
    def evaluate(self, value: Distribution) -> float | None: ...


class IDeficiencyMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self, quality: Distribution, weights: Distribution | None = None
    ) -> float: ...


class IPatternMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self, value: DataFrame, *, column: str, pattern: str
    ) -> float: ...


class IRatioMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self, numerator: Distribution, denominator: Distribution
    ) -> float: ...


class IQuantityComparisonMeasurement(ABC):
    @abstractmethod
    def evaluate(self, baseline: float, current: float) -> float | None: ...


class IProbabilityDistributionMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: Distribution) -> float: ...


class IThroughputMeasurement(ABC):
    @abstractmethod
    def evaluate(self, outcomes: int, elapsed: float) -> float | None: ...


class IIntegerMeasurement(ABC):
    @abstractmethod
    def evaluate(self) -> int: ...


class IFeaturesMeasurement(ABC):
    @abstractmethod
    def evaluate(
        self, features: JointDistribution | DataFrame, target: Labels
    ) -> float: ...


class ITokenCountMeasurement(ABC):
    @abstractmethod
    def evaluate(self, value: str) -> int: ...


class IFlagsMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[bool]]) -> float: ...


class IComparisonMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[object, object]]) -> float: ...


class IAgeMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[float, float]]) -> float: ...


class IFlagPairMeasurement(ABC):
    @abstractmethod
    def evaluate(self, data: Iterable[tuple[bool, bool]]) -> float: ...
