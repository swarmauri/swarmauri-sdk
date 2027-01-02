from collections.abc import Mapping
from swarmauri_core.evaluator_pools.IStructuredPool import (
    IStructuredPool,
    BoundEvaluator,
    Report,
    S,
)
import asyncio
import logging
import threading
from collections.abc import Callable, Sequence
from concurrent import futures
from typing import Any, ClassVar, TypeVar

from pydantic import Field
from swarmauri_core.evaluator_pools.IEvaluatorPool import IEvaluatorPool
from swarmauri_core.evaluator_results.IEvalResult import IEvalResult
from swarmauri_core.evaluators.IEvaluate import IEvaluate
from swarmauri_core.programs.IProgram import IProgram

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.evaluator_results.EvalResultBase import EvalResultBase

from swarmauri_base.evaluator_results.structured import normalize_result
from swarmauri_core.evaluator_results import ICheckResult, IEvaluationResult


logger = logging.getLogger(__name__)
P = TypeVar("P", bound=IProgram)


@ComponentBase.register_model()
class EvaluatorPoolBase(IEvaluatorPool, IStructuredPool, ComponentBase):
    """
    Thread-safe evaluator-pool base class with registry, dispatch and
    aggregation.
    """

    result_factory: ClassVar[type[EvalResultBase]]

    resource: str | None = ResourceTypes.EVALUATOR_POOL.value

    # ── runtime-only attributes (excluded from pydantic serialisation)
    # ──────────
    evaluators: dict[str, IEvaluate] = Field(default_factory=dict)
    lock: Any = Field(default=None, exclude=True)
    executor: Any = Field(default=None, exclude=True)
    aggregation_func: Any = Field(default=None, exclude=True)

    model_config = {"arbitrary_types_allowed": True}

    # ─────────────────────────────────────────────────────────────────────────
    # life-cycle
    # ─────────────────────────────────────────────────────────────────────────
    def __init__(self, **kwargs: Any):
        super().__init__(**kwargs)
        self.evaluators = {}
        self.lock = threading.RLock()
        self.executor = None
        self.aggregation_func = lambda scores: (
            sum(scores) / len(scores) if scores else 0.0
        )

    def initialize(self) -> None:
        try:
            self.executor = futures.ThreadPoolExecutor(max_workers=10)
            logger.info("EvaluatorPool initialised with thread-pool executor")
        except Exception as e:
            logger.exception("Initialisation failed")
            raise RuntimeError(
                f"Failed to initialise evaluator pool: {e}"
            ) from e

    def shutdown(self) -> None:
        try:
            if self.executor:
                self.executor.shutdown(wait=True)
                self.executor = None
            with self.lock:
                self.evaluators.clear()
            logger.info("EvaluatorPool shut down")
        except Exception as e:
            logger.exception("Shutdown failed")
            raise RuntimeError(
                f"Failed to shut down evaluator pool: {e}"
            ) from e

    # ─────────────────────────────────────────────────────────────────────────
    # registry ops
    # ─────────────────────────────────────────────────────────────────────────
    def add_evaluator(
        self, evaluator: IEvaluate, name: str | None = None
    ) -> str:
        if not isinstance(evaluator, IEvaluate):
            raise TypeError("Evaluator must implement IEvaluate")

        name = name or f"evaluator_{len(self.evaluators) + 1}"
        with self.lock:
            if name in self.evaluators:
                raise ValueError(f"Evaluator '{name}' already exists")
            self.evaluators[name] = evaluator
        logger.debug("Added evaluator '%s'", name)
        return name

    def remove_evaluator(self, name: str) -> bool:
        with self.lock:
            removed = self.evaluators.pop(name, None) is not None
        if removed:
            logger.debug("Removed evaluator '%s'", name)
        return removed

    def get_evaluator(self, name: str) -> IEvaluate | None:
        with self.lock:
            return self.evaluators.get(name)

    def get_evaluator_names(self) -> list[str]:
        with self.lock:
            return list(self.evaluators.keys())

    def get_evaluator_count(self) -> int:
        with self.lock:
            return len(self.evaluators)

    # ─────────────────────────────────────────────────────────────────────────
    # evaluation API
    # ─────────────────────────────────────────────────────────────────────────
    def evaluate(
        self, programs: Sequence[P], **kwargs
    ) -> Sequence[IEvalResult]:
        try:
            processed = self.pre_process(programs)
            results = self._dispatch(processed)
            return self.post_process(results)
        except Exception as e:
            logger.exception("evaluate() failed")
            raise RuntimeError(f"Failed to evaluate programs: {e}") from e

    async def evaluate_async(
        self, programs: Sequence[P], **kwargs
    ) -> Sequence[IEvalResult]:
        # The coordinator must not occupy a worker needed by its own tasks.
        return await asyncio.to_thread(self.evaluate, programs, **kwargs)

    def _submit(self, evaluators, subject):
        if evaluators and self.executor is None:
            raise RuntimeError("Initialize the evaluator pool before dispatch")
        return {
            name: self.executor.submit(evaluator.evaluate, subject)
            for name, evaluator in evaluators.items()
        }

    def evaluate_structured(self, subject, evaluators):
        """Run a named snapshot without reducing findings to program scores."""
        results = {}
        for name, future in self._submit(dict(evaluators), subject).items():
            try:
                result = future.result()
                if not isinstance(result, (ICheckResult, IEvaluationResult)):
                    raise TypeError("Expected a structured result")
            except Exception as exc:
                raise RuntimeError(f"Evaluator {name} failed") from exc
            results[name] = result
        return results

    def evaluate_batch(
        self,
        subjects: Mapping[str, S],
        evaluators: Mapping[str, BoundEvaluator[S]],
    ) -> Report:
        """Return named evidence. A failed evaluation aborts the batch."""
        jobs, checks = dict(subjects), dict(evaluators)
        if (
            not jobs
            or not checks
            or any(
                not isinstance(k, str) or not k.strip()
                for k in (*jobs, *checks)
            )
        ):
            raise ValueError("Require named subjects and checks")
        return {
            key: self.evaluate_structured(value, checks)
            for key, value in jobs.items()
        }

    async def evaluate_batch_async(
        self,
        subjects: Mapping[str, S],
        evaluators: Mapping[str, BoundEvaluator[S]],
    ) -> Report:
        return await asyncio.to_thread(
            self.evaluate_batch, dict(subjects), dict(evaluators)
        )

    def _dispatch(self, programs: Sequence[P]) -> Sequence[IEvalResult]:
        with self.lock:
            registered = dict(self.evaluators.items())
        results = []
        for program in programs:
            scores = {}
            metadata = {}
            errors = []
            for name, future in self._submit(registered, program).items():
                try:
                    scores[name], metadata[name] = normalize_result(
                        future.result()
                    )
                except Exception as exc:
                    logger.error("Evaluator '%s' failed: %s", name, exc)
                    scores[name] = 0.0
                    metadata[name] = {"error": str(exc) or type(exc).__name__}
                    errors.append(name)
            results.append(
                self._create_eval_result(
                    program,
                    scores,
                    {
                        "evaluator_metadata": metadata,
                        "incomplete": bool(errors) or not registered,
                        "failed_evaluators": errors,
                    },
                )
            )
        return results

    # ─────────────────────────────────────────────────────────────────────────
    # aggregation
    # ─────────────────────────────────────────────────────────────────────────
    def aggregate(self, scores: Sequence[float]) -> float:
        if not scores:
            raise ValueError("Cannot aggregate an empty score list")
        return self.aggregation_func(list(scores))

    def set_aggregation_function(
        self, func: Callable[[Sequence[float]], float]
    ) -> None:
        if not callable(func):
            raise TypeError("Aggregation function must be callable")
        # sanity-check signature
        result = func([0.5, 0.5])
        if not isinstance(result, (int, float)):
            raise TypeError("Aggregation function must return a numeric value")
        self.aggregation_func = func

    # ─────────────────────────────────────────────────────────────────────────
    # result helpers / hooks
    # ─────────────────────────────────────────────────────────────────────────
    def _create_eval_result(
        self,
        program: IProgram,
        scores: dict[str, float],
        metadata: dict[str, Any],
    ) -> IEvalResult:
        agg_score = self.aggregate(scores.values()) if scores else 0.0
        return self.result_factory(
            program=program,
            score=agg_score,
            metadata={
                "evaluator_scores": scores,
                "aggregate_score": agg_score,
                **metadata,
            },
        )

    def pre_process(self, programs: Sequence[P]) -> Sequence[P]:
        return programs

    def post_process(
        self, results: Sequence[IEvalResult]
    ) -> Sequence[IEvalResult]:
        return results
