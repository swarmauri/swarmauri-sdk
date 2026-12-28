from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_evaluator_missingness import (
    MissingnessEvaluator,
    PackageCheck,
    WorkCheck,
)

agent = MissingnessEvaluator()
work = agent.evaluate(
    WorkCheck(steps={"build"}, completed={"build"}, evidence={"test log"})
)
verified = agent.evaluate(
    WorkCheck(
        steps={"build"},
        completed={"build"},
        evidence={"test log"},
        supplied={"test log"},
        baseline=work.rates,
    )
)
print(
    verified.percentage,
    verified.euclidean_distance,
    verified.js_divergence_nats,
)

with TemporaryDirectory() as directory:
    root = Path(directory)
    (root / "README.md").write_text("# Example", encoding="utf-8")
    package = agent.evaluate(PackageCheck(root=root, files={"README.md"}))
    print(work.missing, package.missing)
