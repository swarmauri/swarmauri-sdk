"""Exercise generated providers, workflows and test functions after exact validation."""

import sys
import runpy
from pathlib import Path

folder = Path(sys.argv[1])
sys.path.extend(
    [
        str(folder),
        str(folder / "pkgs/80-facades/swarmauri"),
        *map(str, (folder / "pkgs/40-standards").iterdir()),
    ]
)
from runtime import registry  # noqa: E402

assert len(registry) == 12
for i in range(4):
    stages = runpy.run_path(str(folder / f"workflows/pipeline_{i}.py"))["run"]()
    suite = runpy.run_path(str(folder / f"tests/test_pipeline_{i}.py"))
    for j in range(3 * i, 3 * i + 3):
        suite[f"test_stage_{j}"]()
        assert suite[f"Stage{j}"]().route() == stages[j % 3]
