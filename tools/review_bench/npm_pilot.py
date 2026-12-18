"""One local development task. Exercise two independent collector patches."""

import ast
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
from time import perf_counter
from unittest.mock import patch

from session_budget import LocalPilot
from swarmauri_core.evaluator_results import (
    EvaluationContext,
    SubjectRef,
    Evidence,
    Expectation,
)
from swarmauri_evaluator_composite import (
    Assessment,
    CompositeEvaluator,
    Criterion,
    Experiment,
    Profile,
    plan_wave,
)
from swarmauri_toolkit_review import collector
from swarmauri_toolkit_review.service import invoke

HERE = Path(__file__).parent
ORIGINAL = HERE / "results/live/collector.py.txt"
# Disjoint edits to the original function. No benchmark flags in production.
FIELDS = """                    if not isinstance(node, dict) or not isinstance(root, dict):
                        raise ValueError("Expected npm metadata objects")
                    groups = (
                        "dependencies",
                        "devDependencies",
                        "optionalDependencies",
                        "peerDependencies",
                    )
                    for field in groups:
                        for obj in (node, root):
                            entries = obj.get(field, {})
                            if not isinstance(entries, dict) or any(
                                not key.strip() or not isinstance(spec, str)

                                for key, spec in entries.items()
                            ):
                                raise ValueError("Invalid dependency map")
                    for field in ("name", "version", *groups):
"""
DETAIL = """                        if field not in ("name", "version"):
                            left = node.get(field, {})
                            right = root.get(field, {})
                            for package in sorted(left.keys() | right.keys()):
                                # Omit private specs.
                                self.add(
                                    "consistency",
                                    f"{lock}#{field}/{package}",
                                    name,
                                    lock,
                                    (left.get(package) == right.get(package), True),
                                )
                            continue
"""


def source(changes):
    text = ORIGINAL.read_text(encoding="utf8")
    start = text.index("                    for field in (\n")
    stop = text.index(
        "                        if field in node or field in root:", start
    )
    return (
        text[:start]
        + (FIELDS if "scope" in changes else text[start:stop])
        + (DETAIL if "detail" in changes else "")
        + text[stop:]
    )


# Independent oracles. No test depends on reported scores or timing.
def assess(check):
    def scan(field, left, right):
        return check({"name": "client", field: left}, {"name": "client", field: right})

    def drift(field):
        return scan(field, {"@org/core": "1"}, {"@org/core": "2"})

    bad = scan("dependencies", {"a": 123}, {"a": 123})
    missing = scan("devDependencies", {"required": "1"}, {"extra": "2"})
    changed = scan("dependencies", {"a": "private-url", "b": "2"}, {"a": "1", "b": "2"})
    clean = scan("dependencies", {"a": "1"}, {"a": "1"})
    return {
        "coverage:peers": drift("peerDependencies")["status"] == "blocked",
        "coverage:optional": drift("optionalDependencies")["status"] == "blocked",
        "conformance:malformed": bad["status"] == "inspect" and not bad.get("snapshot"),
        "correctness:targets": {a["item"] for a in missing["actions"]}
        == {
            "package-lock.json#devDependencies/required",
            "package-lock.json#devDependencies/extra",
        },
        "correctness:pinpoint": [a["item"] for a in changed["actions"]]
        == ["package-lock.json#dependencies/a"],
        "correctness:clean": clean["status"] == "ready" and not clean["actions"],
        "conformance:redact": "private-url" not in json.dumps(changed),
    }


def run():
    overall = perf_counter()
    budget = LocalPilot()
    barrier = Barrier(2, timeout=15)

    def experiment(names, installed=False):
        session = budget.start()
        start = perf_counter()
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            path = folder / "variant.py"
            if not installed:
                path.write_text(source(names), encoding="utf8")
                spec = spec_from_file_location("swarmauri_toolkit_review.variant", path)
                module = module_from_spec(spec)
                spec.loader.exec_module(module)
            else:
                path = Path(collector.__file__)
                if ast.dump(ast.parse(path.read_text())) != ast.dump(
                    ast.parse(source(names))
                ):
                    raise ValueError(
                        "Integrated implementation differs from reconciliation"
                    )
            revision = sha256(path.read_bytes()).hexdigest()

            def check(node, lock):
                (folder / "package.json").write_text(json.dumps(node))
                (folder / "package-lock.json").write_text(
                    json.dumps({"packages": {"": lock}})
                )
                if installed:
                    return invoke(folder, "discover_quality", {})
                return module.discover_quality(folder, module.DiscoveryRequest())

            if len(names) == 1:
                barrier.wait()
            results = assess(check)
            ctx = EvaluationContext(
                SubjectRef("python", "collector", revision),
                "npm",
                "root-lock-v1",
                str(session),
            )
            evidence = Evidence(
                "npm_pilot.py", revision, "fixture replay", "verified", digest=revision
            )
            rules = []
            for key, ok in results.items():
                dim, label = key.split(":")
                rules.append(
                    Criterion(
                        dim,
                        Expectation(label, label, "npm"),
                        evidence,
                        (ok, True) if dim == "correctness" else (ok,),
                    )
                )
            profile = Profile(
                CompositeEvaluator().evaluate(Assessment(ctx, tuple(rules)))
            )
            return profile, dict(
                session=session,
                revision=revision,
                tokens=0,
                seconds=perf_counter() - start,
                dimensions=profile.vector(),
                checks=results,
            )

    records = {}
    with patch("subprocess.Popen", side_effect=RuntimeError("No subprocess allowed")):
        base, records["baseline"] = experiment(())
        start = perf_counter()
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = {
                key: pool.submit(experiment, (key,)) for key in ("scope", "detail")
            }
            trials = []
            for key, future in futures.items():
                profile, records[key] = future.result()
                trials.append(Experiment(key, base.identity, profile, frozenset({key})))
        parallel = perf_counter() - start
        wave = plan_wave(base, trials, values={k: 1 for k in base.cells()}, workers=2)
        names = tuple(t.name for t in wave.selected)
        combined, records["combined"] = experiment(names)
        wave.accept(combined)
        final, records["integrated"] = experiment(names, True)
        wave.accept(final)
        if final.report.verdict != "ready":
            raise ValueError("Verification failed")
    return dict(
        seconds=perf_counter() - overall,
        local_runs=records,
        parallel_seconds=parallel,
        selected=names,
        verified_gains=sorted(wave.gains),
        model_sessions=0,
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
