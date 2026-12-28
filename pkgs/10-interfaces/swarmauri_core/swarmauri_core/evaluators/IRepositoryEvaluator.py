from abc import abstractmethod
from .IEvaluator import IEvaluator
from .subjects import RepositorySnapshot, EvaluationReport


class IRepositoryEvaluator(IEvaluator[RepositorySnapshot, EvaluationReport]):
    @abstractmethod
    def evaluate(
        self, subject: RepositorySnapshot, **kwargs
    ) -> EvaluationReport: ...
