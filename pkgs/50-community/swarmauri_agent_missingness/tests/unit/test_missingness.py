"""Verify missingness and both comparison scores."""

from math import log, sqrt

import pandas as pd
import pytest
from swarmauri_agent_missingness import (
    DataCheck,
    Gap,
    MissingnessAgent,
    PackageCheck,
    WorkCheck,
)


@pytest.mark.unit
def test_records():
    report = MissingnessAgent().exec(
        DataCheck(
            data=[{"a": 0, "b": False}, {"a": [], "b": pd.NA}],
            fields=("a", "b", "c"),
        )
    )
    assert (report.total, report.missing, report.percentage) == (6, 3, 50)
    assert report.rates == {"a": 0, "b": 0.5, "c": 1}
    assert report.gaps == [
        Gap(item="b", row=1),
        Gap(item="c", row=0),
        Gap(item="c", row=1),
    ]
    assert report.euclidean_distance == pytest.approx(sqrt(1.25))
    assert report.js_divergence_nats == pytest.approx(
        (log(2) + 0.21576155433883565) / 3
    )


@pytest.mark.unit
def test_shift_with_equal_missingness():
    agent = MissingnessAgent()
    old = agent.exec(DataCheck(data={"a": None, "b": 1}))
    new = agent.exec(
        DataCheck(
            data=pd.DataFrame({"b": [float("nan")], "a": [1]}, index=[9]),
            baseline=old.rates,
        )
    )
    assert old.percentage == new.percentage == 50
    assert new.euclidean_distance == pytest.approx(sqrt(2))
    assert new.js_divergence_nats == pytest.approx(log(2))
    assert new.gaps == [Gap(item="b", row=0)]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_work_batch():
    agent = MissingnessAgent()
    check = WorkCheck(
        requirements={"A"},
        satisfied={"A"},
        steps={"A"},
        evidence={"log"},
        supplied={"other"},
    )
    first = agent.exec(check)
    assert first.missing == 2
    assert first.gaps == [Gap(item="evidence:log"), Gap(item="step:A")]
    same = check.model_copy(update={"baseline": first.rates})
    assert await agent.abatch([check, same]) == agent.batch([check, same])
    report = await agent.aexec(same)
    assert report.js_divergence_nats == report.euclidean_distance == 0


@pytest.mark.unit
def test_package(tmp_path):
    check = PackageCheck(
        root=tmp_path,
        files={"README.md"},
        entry_points={"swarmauri.agents": {"A", "B"}},
    )
    assert MissingnessAgent().exec(check).missing == 3
    (tmp_path / "pyproject.toml").write_text(
        '[project.entry-points."swarmauri.agents"]\nA="demo:A"',
        encoding="utf-8",
    )
    report = MissingnessAgent().exec(check)
    assert report.gaps == [
        Gap(item="file:README.md"),
        Gap(item="entry:swarmauri.agents:B"),
    ]
    with pytest.raises(ValueError, match="relative"):
        MissingnessAgent().exec(
            PackageCheck(root=tmp_path, files={"../outside"})
        )


@pytest.mark.unit
@pytest.mark.parametrize(
    "check",
    [
        DataCheck(data=[]),
        WorkCheck(),
        DataCheck(data={"a": 1}, baseline={"b": 0}),
    ],
)
def test_invalid_scope(check):
    with pytest.raises(ValueError):
        MissingnessAgent().exec(check)
