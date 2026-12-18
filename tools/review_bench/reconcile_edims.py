"""Local paired replay of independently built artifact variants."""

import ast
from concurrent.futures import ThreadPoolExecutor
from email.parser import BytesParser
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import sys
import tarfile
from time import perf_counter
import zipfile

from swarmauri_core.evaluator_results import (
    EvaluationContext,
    SubjectRef,
    Evidence,
    Expectation,
)
from swarmauri_evaluator_composite import (
    Assessment,
    Criterion,
    CompositeEvaluator,
    Experiment,
    Profile,
    plan_wave,
)
from swarmauri_evaluatorpool_default import EvaluatorPool


def inspect(job):
    task, folder, path, member, reference, phase = job
    (wheel,) = (folder / phase).glob("*.whl")
    (sdist,) = (folder / phase).glob("*.tar.gz")
    with zipfile.ZipFile(wheel) as z, tarfile.open(sdist) as tar:
        (meta,) = [n for n in z.namelist() if n.endswith(".dist-info/METADATA")]
        version = BytesParser().parsebytes(z.read(meta))["Version"]
        if member.endswith("py.typed"):
            present = member in z.namelist() and any(
                n.endswith("/" + member) for n in tar.getnames()
            )
            dim, values = "missingness", (present,)
        else:
            (node,) = [
                n
                for n in ast.parse(z.read(member)).body
                if isinstance(n, ast.Assign)
                and any(
                    isinstance(t, ast.Name) and t.id == "__version__" for t in n.targets
                )
            ]
            dim, values = "consistency", (ast.literal_eval(node.value), version)
    digest = sha256(wheel.read_bytes() + sdist.read_bytes()).hexdigest()
    return task, path, dim, values, (version, reference), digest


def run(bundles, workers):
    start = perf_counter()
    evaluator = CompositeEvaluator()
    pool = EvaluatorPool()
    pool.initialize()

    def evaluate(rows):
        revision = sha256(repr(sorted(rows)).encode()).hexdigest()
        context = EvaluationContext(
            SubjectRef("artifacts", "release", revision),
            "wheel and sdist",
            "release-v1",
            revision,
        )
        rules = []
        for task, path, dim, values, drift, digest in rows:
            evidence = Evidence(path, revision, "archive read", "verified", digest)
            for d, observations in [(dim, values), ("drift", drift)]:
                rules.append(
                    Criterion(
                        d,
                        Expectation(task + "/" + path, d, "release"),
                        evidence,
                        observations,
                    )
                )
        return Profile(evaluator.evaluate(Assessment(context, tuple(rules)), pool=pool))

    schedule = []
    chosen = set()
    try:
        with ThreadPoolExecutor(max_workers=workers) as executor:

            def read(selected):
                jobs = [
                    (*job, "after" if task in selected else "before")
                    for task, jobs in bundles.items()
                    for job in jobs
                ]
                return list(executor.map(inspect, jobs))

            current = read(chosen)
            baseline = evaluate(current)
            initial = baseline.vector()
            variants = read(set(bundles))
            values = {k: 1 for k, v in baseline.cells().items() if v == 0}
            while baseline.report.verdict != "ready":

                def candidate(task):
                    rows = [
                        new if old[0] == task else old
                        for old, new in zip(current, variants, strict=True)
                    ]
                    return Experiment(
                        task,
                        baseline.identity,
                        evaluate(rows),
                        frozenset(job[2] for job in bundles[task]),
                    )

                experiments = list(
                    executor.map(candidate, sorted(set(bundles) - chosen))
                )
                wave = plan_wave(baseline, experiments, workers=workers, values=values)
                if not wave.selected:
                    raise ValueError("No verified progress")
                names = [e.name for e in wave.selected]
                tentative = chosen.union(names)
                current = read(tentative)
                baseline = wave.accept(evaluate(current))
                chosen = tentative
                schedule.append(
                    dict(
                        tasks=names, gains=sorted(wave.gains), quality=baseline.vector()
                    )
                )
    finally:
        pool.shutdown()
    return dict(
        seconds=perf_counter() - start,
        initial=initial,
        waves=schedule,
        final=baseline.vector(),
        revision=baseline.identity[1],
    )


def benchmark(home, root):
    data = json.loads((home / "artifacts.json").read_text())
    members = json.loads((home / "artifact-quality.json").read_text())["changed_files"]
    bundles = {
        task: [
            (task, root / (task + str(i)), path, members[path], v["before"]["version"])
            for i, (path, v) in enumerate(info["builds"].items())
        ]
        for task, info in data.items()
        if info["builds"]
    }
    samples = {1: [], 4: []}
    for n in range(4):
        for workers in (1, 4) if n % 2 == 0 else (4, 1):
            samples[workers].append(run(bundles, workers))
    if len({r["revision"] for group in samples.values() for r in group}) != 1:
        raise ValueError("Inconsistent final revisions")
    result = {}
    for workers, group in samples.items():
        times = [item["seconds"] for item in group]
        result[workers] = dict(
            times=times,
            median=median(times),
            schedule=group[0]["waves"],
            initial=group[0]["initial"],
            final=group[0]["final"],
            revision=group[0]["revision"],
        )
        print(workers, len(group[0]["waves"]), times, median(times), group[0]["final"])
    return result


if __name__ == "__main__":
    output = benchmark(Path(sys.argv[1]), Path(sys.argv[2]))
    Path(sys.argv[3]).write_text(json.dumps(output, indent=2))
