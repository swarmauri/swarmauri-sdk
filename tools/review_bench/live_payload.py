"""Verify actual artifact payload changes and compare scoped assessments."""

from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
import sys
import zipfile

from swarmauri_evaluator_composite import (
    Assessment,
    CompositeEvaluator,
    Criterion,
    Profile,
)
from swarmauri_core.evaluator_results import (
    EvaluationContext,
    Evidence,
    Expectation,
    SubjectRef,
)


def assess(home, build_root):
    evidence = json.loads((home / "artifacts.json").read_text())
    payload = {}
    rows = {"before": [], "after": []}
    for task, info in evidence.items():
        for i, (file, record) in enumerate(info["builds"].items()):
            directory = build_root / (task + str(i))
            (wheel,) = (directory / "before").glob("*.whl")
            other = directory / "after" / wheel.name
            with zipfile.ZipFile(wheel) as a, zipfile.ZipFile(other) as b:
                assert a.testzip() is None and b.testzip() is None
                (changed,) = [
                    n
                    for n in set(a.namelist()) | set(b.namelist())
                    if not n.endswith("/RECORD")
                    and (
                        n not in a.namelist()
                        or n not in b.namelist()
                        or a.read(n) != b.read(n)
                    )
                ]
                assert file.endswith(changed)
                source = directory / "source" / changed
                if not source.is_file():
                    source = directory / "source/src" / changed
                assert b.read(changed) == source.read_bytes()
            payload[file] = changed
            for phase, artifact in (("before", wheel), ("after", other)):
                rec = record[phase]
                proof = Evidence(
                    artifact.name,
                    phase,
                    "wheel and sdist inspection",
                    "verified",
                    digest=sha256(artifact.read_bytes()).hexdigest(),
                )

                def add(dim, expected, values):
                    rows[phase].append(
                        Criterion(
                            dim,
                            Expectation(
                                task + "/" + file, expected, "artifact contract"
                            ),
                            proof,
                            values,
                        )
                    )

                if file.endswith("py.typed"):
                    add(
                        "missingness",
                        "Marker in wheel and sdist",
                        (rec["wheel"] and rec["sdist"],),
                    )
                else:
                    add(
                        "consistency",
                        "Module literal equals wheel version",
                        (rec["literal"], rec["version"]),
                    )
                add(
                    "drift",
                    "Keep distribution version unchanged",
                    (rec["version"], record["before"]["version"]),
                )

    reports = []
    for phase, facts in rows.items():
        context = EvaluationContext(
            SubjectRef("artifacts", "wheel-set", phase),
            "release metadata",
            "release-v1",
            phase,
        )
        reports.append(CompositeEvaluator().evaluate(Assessment(context, tuple(facts))))
    change = Profile(reports[0]).compare(Profile(reports[1]))
    record = dict(
        changed_files=payload,
        assessments=[asdict(r) for r in reports],
        comparison={
            k: sorted(v) if isinstance(v, set) else v for k, v in change.items()
        },
    )
    (home / "artifact-quality.json").write_text(json.dumps(record, indent=2))
    return reports, change


if __name__ == "__main__":
    reports, delta = assess(Path(sys.argv[1]), Path(sys.argv[2]))
    for report in reports:
        print(report.verdict, report.counts, report.measurements)
    print(len(delta["improved"]), len(delta["regressed"]))
