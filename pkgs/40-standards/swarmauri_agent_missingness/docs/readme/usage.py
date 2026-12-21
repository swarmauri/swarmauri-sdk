from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_missingness import (
    MissingnessAgent,
    PackageCheck,
    WorkCheck,
)

agent = MissingnessAgent()
work = agent.exec(
    WorkCheck(steps={"build"}, completed={"build"}, evidence={"test log"})
)
verified = agent.exec(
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
    package = agent.exec(PackageCheck(root=root, files={"README.md"}))
    print(work.missing, package.missing)
