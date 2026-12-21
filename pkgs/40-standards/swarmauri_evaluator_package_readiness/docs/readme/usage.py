from tempfile import TemporaryDirectory
from pathlib import Path
from swarmauri_evaluator_package_readiness import (
    PackageReadinessEvaluator,
    PackageReview,
)

with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "pyproject.toml").write_text(
        '[project]\nname="demo"', encoding="utf-8"
    )
    request = PackageReview(root=root, package=".", sdk=False)
    report = PackageReadinessEvaluator().evaluate(request)
    print(
        next(
            row.criterion.id
            for row in report.children
            if row.outcome == "fail"
        )
    )
