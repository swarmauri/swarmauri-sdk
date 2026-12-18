from collections.abc import Mapping
from math import isfinite
from numbers import Real
from typing import Any
from dataclasses import asdict

from pydantic import TypeAdapter
from swarmauri_core.evaluator_results import IEvalResult, EvaluationResult
from .EvalResultBase import EvalResultBase

result_schema = TypeAdapter(EvaluationResult)


def normalize_result(value: Any) -> tuple[float, dict[str, Any]]:
    """Normalize supported program results without inventing a missing score."""
    if isinstance(value, IEvalResult):
        score, metadata = value.score, value.metadata
    elif isinstance(value, Mapping):
        score, metadata = value["score"], value.get("metadata", {})
    elif isinstance(value, tuple) and len(value) == 2:
        score, metadata = value
    else:
        raise TypeError("Expected a result, mapping or (score, metadata)")
    if (
        isinstance(score, bool)
        or not isinstance(score, Real)
        or not isfinite(score)
    ):
        raise ValueError("Expected a finite numeric score")
    if not isinstance(metadata, Mapping):
        raise TypeError("Expected metadata mapping")
    return float(score), dict(metadata)


def as_program_result(result: EvaluationResult, program, scoring=None):
    """Require an explicit conversion for unscored structured assessments."""
    if result.score is None and scoring is None:
        raise ValueError("A scoring policy is required")
    value = result.score if scoring is None else scoring(result)
    score, metadata = normalize_result((value, asdict(result)))
    return EvalResultBase(score=score, metadata=metadata, program=program)
