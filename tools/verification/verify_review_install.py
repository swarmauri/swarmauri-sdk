"""Verify the installed packages from outside the SDK source path."""

import json
import subprocess
import re
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter
from zipfile import ZipFile
import tarfile
import sys

from swarmauri_benchmark_pythonbindings import PythonBindingsBenchmark
from swarmauri_toolkit_review.contracts import bound_names
from swarmauri_plugin_repo_review import RepoReviewPlugin
from swarmauri_plugin_review_bench import ReviewBenchPlugin
from swarmauri_core.models.ITextGenerationModel import GenerationRequest
from swarmauri_model_simulated import SimulatedModel
from swarmauri_model_replay import ReplayModel


def verify(dist):
    plugin = RepoReviewPlugin()
    plugin.validate()
    root = Path(__file__).resolve().parents[2]
    market = json.loads(
        (root / ".agents/plugins/marketplace.json").read_text()
    )
    (entry,) = [p for p in market["plugins"] if p["name"] == "repo-review"]
    source = root / entry["source"]["path"]
    guide = (root / "docs/multidimensional-evaluation.md").read_text(
        encoding="utf-8"
    )
    links = re.findall(r"\]\(([^)]*/repo-review/[^)]+)\)", guide)
    if len(links) < 2 or any(
        not (root / "docs" / link).is_file() for link in links
    ):
        raise ValueError("Unavailable Repo Review documentation")
    cli = Path(sys.executable).parent / "swarmauri-review"
    if sys.platform == "win32":
        cli = cli.with_suffix(".exe")
    schema = json.loads(
        subprocess.check_output([cli, "evaluate_quality", "--schema"])
    )
    if "snapshots" not in schema["required"]:
        raise ValueError("Missing quality evaluation request schema")
    expected = {
        f.relative_to(source).as_posix(): f.read_bytes().replace(
            b"\r\n", b"\n"
        )
        for f in source.rglob("*")
        if f.is_file()
    }
    if len(expected) != 17:
        raise ValueError(
            "Expected two manifests, README, seven skills and seven references"
        )
    for name in (
        "swarmauri_plugin_repo_review",
        "swarmauri_plugin_review_bench",
        "swarmauri_benchmark_pythonbindings",
        "swarmauri_benchmark_repositorydevelopment",
    ):
        (wheel,) = dist.glob(name + "-*.whl")
        (archive,) = dist.glob(name + "-*.tar.gz")
        with ZipFile(wheel) as z, tarfile.open(archive) as t:
            contents = {p.split("/", 1)[-1]: p for p in t.getnames()}
            for path in z.namelist():
                if path.startswith(name + "/"):
                    if z.read(path) != t.extractfile(contents[path]).read():
                        raise ValueError(path)
            if name == "swarmauri_plugin_repo_review":
                for asset, data in expected.items():
                    if (
                        z.read(name + "/repo-review/" + asset).replace(
                            b"\r\n", b"\n"
                        )
                        != data
                    ):
                        raise ValueError(asset)
    with TemporaryDirectory() as temp:
        output = plugin.marketplace(Path(temp) / "market")
        for asset, data in expected.items():
            if (output / "repo-review" / asset).read_bytes().replace(
                b"\r\n", b"\n"
            ) != data:
                raise ValueError(asset)
    for model in (SimulatedModel(), ReplayModel(records={"check": "yes"})):
        receipt = model.generate(GenerationRequest("check"))
        if receipt.input_tokens + receipt.output_tokens > 1000:
            raise ValueError("Invalid receipt")
    checks = PythonBindingsBenchmark.checks(bound_names)
    if len(checks) != 14 or not all(checks.values()):
        raise ValueError(checks)
    bench = ReviewBenchPlugin()
    results = bench.replay()
    times = []
    for _ in range(9):
        start = perf_counter()
        if bench.replay() != results:
            raise ValueError("Unstable replay")
        times.append((perf_counter() - start) * 1000)
    if results["routed"][1:] != [102, 40]:
        raise ValueError(results)
    print(
        json.dumps(
            dict(
                assets=len(expected),
                checks=len(checks),
                routed=results["routed"][1:],
                median_replay_ms=median(times),
                live_inference_calls=0,
            )
        )
    )


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
