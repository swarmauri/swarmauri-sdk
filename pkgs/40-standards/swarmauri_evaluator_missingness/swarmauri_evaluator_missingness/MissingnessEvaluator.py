"""Compare observed gaps with a complete or historical reference."""

from collections.abc import Callable
import tomllib
from pathlib import Path
from typing import Annotated, Literal

import pandas as pd
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from swarmauri_base.evaluators import StructuredEvaluatorBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_divergence_kl import KLDivergence
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence
from swarmauri_measurement_missingness import MissingnessMeasurement
from swarmauri_metric_euclidean import EuclideanMetric

Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Rate = Annotated[float, Field(ge=0, le=1)]


class _Check(BaseModel):
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    baseline: dict[str, Rate] | None = None


class DataCheck(_Check):
    """Evaluate a table, one record, or a list of records."""

    data: pd.DataFrame | dict[str, object] | list[dict[str, object]]
    fields: tuple[Name, ...] = ()


class WorkCheck(_Check):
    """Compare required identifiers with observed identifiers by category."""

    requirements: set[Name] = Field(default_factory=set)
    satisfied: set[Name] = Field(default_factory=set)
    evidence: set[Name] = Field(default_factory=set)
    supplied: set[Name] = Field(default_factory=set)
    steps: set[Name] = Field(default_factory=set)
    completed: set[Name] = Field(default_factory=set)


class PackageCheck(_Check):
    """Check files and named entry points without importing the package."""

    root: Path
    files: set[Name] = {"pyproject.toml", "README.md", "LICENSE", "NOTICE"}
    entry_points: dict[Name, set[Name]] = Field(default_factory=dict)


class Gap(BaseModel):
    """Identify a missing item or a zero-based row within a field."""

    item: str
    row: int | None = None


class MissingnessReport(BaseModel):
    total: int
    missing: int
    percentage: float
    gaps: list[Gap]
    rates: dict[str, Rate]
    baseline: dict[str, Rate]
    euclidean_distance: float
    js_divergence_nats: float


def _table(check: DataCheck) -> pd.DataFrame:
    data = check.data
    frame = (
        data
        if isinstance(data, pd.DataFrame)
        else pd.DataFrame(
            [data] if isinstance(data, dict) else data, dtype=object
        )
    )
    if not frame.columns.is_unique or any(
        not isinstance(c, str) for c in frame
    ):
        raise ValueError("Use unique string column names")
    if len(set(check.fields)) != len(check.fields):
        raise ValueError("Duplicate field")
    return frame.reindex(columns=check.fields) if check.fields else frame


def _work(check: WorkCheck) -> dict[str, bool]:
    return {
        f"{category}:{name}": name in observed
        for category, required, observed in (
            ("requirement", check.requirements, check.satisfied),
            ("evidence", check.evidence, check.supplied),
            ("step", check.steps, check.completed),
        )
        for name in sorted(required)
    }


def _package(check: PackageCheck) -> dict[str, bool]:
    root = check.root.resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)

    def local(name: str) -> Path:
        path = (root / name).resolve()
        if Path(name).anchor or not path.is_relative_to(root):
            raise ValueError("File must be relative to the package root")
        return path

    found = {
        f"file:{name}": local(name).is_file() for name in sorted(check.files)
    }
    if check.entry_points:
        manifest = local("pyproject.toml")
        project = (
            tomllib.loads(manifest.read_text(encoding="utf-8")).get(
                "project", {}
            )
            if manifest.is_file()
            else {}
        )
        groups = project.get("entry-points", {})
        for group, names in check.entry_points.items():
            for name in sorted(names):
                target = groups.get(group, {}).get(name)
                found[f"entry:{group}:{name}"] = isinstance(
                    target, str
                ) and bool(target.strip())
    return found


def _divergence(kl, current: list[float], reference: list[float]) -> float:
    """Average Jensen-Shannon divergence of aligned missing/present pairs."""
    if type(kl) is KLDivergence:
        js = JensenShannonDivergence()
        return sum(
            js.evaluate((p, 1 - p), (q, 1 - q))
            for p, q in zip(current, reference, strict=True)
        ) / len(current)
    total = 0.0
    for p, q in zip(current, reference, strict=True):
        midpoint = [(p + q) / 2, ((1 - p) + (1 - q)) / 2]
        total += (
            kl.evaluate([p, 1 - p], midpoint)
            + kl.evaluate([q, 1 - q], midpoint)
        ) / 2
    return total / len(current)


DataEvaluationRequest = DataCheck
WorkEvaluationRequest = WorkCheck
PackageEvaluationRequest = PackageCheck
Request = DataCheck | WorkCheck | PackageCheck


@ComponentBase.register_type(StructuredEvaluatorBase, "MissingnessEvaluator")
class MissingnessEvaluator(StructuredEvaluatorBase):
    """Compare rates with per-call providers to avoid sharing mutable state."""

    type: Literal["MissingnessEvaluator"] = "MissingnessEvaluator"
    measurement_factory: Callable[[], MissingnessMeasurement] = Field(
        default=MissingnessMeasurement, exclude=True
    )
    metric_factory: Callable[[], EuclideanMetric] = Field(
        default=EuclideanMetric, exclude=True
    )
    kl_factory: Callable[[], KLDivergence] = Field(
        default=KLDivergence, exclude=True
    )

    def evaluate_detailed(self, subject: Request):
        source = (
            "claims"
            if isinstance(subject, WorkCheck)
            else "filesystem"
            if isinstance(subject, PackageCheck)
            else "data"
        )
        report = self.evaluate(subject)
        return {
            "report": report.model_dump(),
            "source": source,
            "units": {
                "percentage": "percent",
                "euclidean_distance": "fractional rates",
                "js_divergence_nats": "nats",
            },
            "new_gaps": [
                k for k, v in report.rates.items() if v > report.baseline[k]
            ],
            "improved": [
                k for k, v in report.rates.items() if v < report.baseline[k]
            ],
        }

    def evaluate(self, subject: Request, **kwargs) -> MissingnessReport:
        check = subject
        if isinstance(check, DataCheck):
            frame = _table(check)
        elif isinstance(check, (WorkCheck, PackageCheck)):
            found = (
                _work(check)
                if isinstance(check, WorkCheck)
                else _package(check)
            )
            frame = pd.DataFrame(
                [{key: True if ok else None for key, ok in found.items()}]
            )
        else:
            raise TypeError("Expected a DataCheck, WorkCheck or PackageCheck")
        if frame.empty:
            raise ValueError("Provide at least one item to evaluate")
        measurement = self.measurement_factory()
        rates = {
            key: float(value) / 100
            for key, value in measurement.get_column_missingness(frame).items()
        }
        baseline = (
            check.baseline
            if check.baseline is not None
            else dict.fromkeys(rates, 0.0)
        )
        if rates.keys() != baseline.keys():
            raise ValueError("Baseline must match the evaluated items")
        current = list(rates.values())
        reference = [baseline[key] for key in rates]
        gaps = [
            Gap(
                item=key,
                row=int(row) if isinstance(check, DataCheck) else None,
            )
            for key, mask in frame.isna().items()
            for row in mask.to_numpy().nonzero()[0]
        ]
        return MissingnessReport(
            total=frame.size,
            missing=len(gaps),
            percentage=measurement.evaluate(frame),
            gaps=gaps,
            rates=rates,
            baseline=baseline,
            euclidean_distance=self.metric_factory().distance(
                current, reference
            ),
            js_divergence_nats=_divergence(
                self.kl_factory(), current, reference
            ),
        )
