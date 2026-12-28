from abc import abstractmethod
from .IEvaluator import IEvaluator
from .subjects import Candidate, EvaluationReport


class ICandidateEvaluator(IEvaluator[Candidate, EvaluationReport]):
    @abstractmethod
    def evaluate(self, subject: Candidate, **kwargs) -> EvaluationReport: ...
