import pytest


@pytest.mark.unit
def test_pairing_and_timeouts():
    from swarmauri_benchmark_repositorydevelopment.score import paired

    with pytest.raises(ValueError):
        paired([])
    rows = [
        dict(
            task=i,
            arm=arm,
            repeat=r,
            action=5,
            completion=None if arm == "control" else 10,
            tokens=100,
            budget=20,
            snapshot="abc",
            model="test",
            prompt_digest="p",
            permissions="local",
            incorrect_edits=0,
            unauthorized=0,
        )
        for i in range(24)
        for r in (1, 2, 3)
        for arm in ("control", "review")
    ]
    assert paired(rows)["completion"]["interval"] == [0.5, 0.5]
    with pytest.raises(ValueError):
        paired(rows + [rows[0]])


@pytest.mark.unit
def test_unknown_is_a_miss_and_duplicates_are_counted():
    from swarmauri_benchmark_repositorydevelopment.score import detection

    outcome = detection(
        [
            dict(
                required=["file", "proof"],
                reported=["file", "file"],
                critical=True,
                clean=False,
                verdict="indeterminate",
                actions=["verify"],
                recommendations=["verify"],
            )
        ]
    )
    assert outcome["recall"] == 0.5
    assert outcome["duplicates"] == 1
    assert outcome["useful_top_three"] == 1


@pytest.mark.unit
def test_small_registered_trial():
    from swarmauri_benchmark_repositorydevelopment.score import paired

    rows = [
        dict(
            task="t",
            arm=arm,
            repeat=1,
            action=1,
            completion=2,
            budget=3,
            tokens=n,
            snapshot="s",
            model="m",
            prompt_digest="p",
            permissions="r",
            incorrect_edits=0,
            unauthorized=0,
        )
        for arm, n in [("control", 8), ("review", 4)]
    ]
    assert (
        paired(rows, tasks=1, repeats=1)["tokens"]["median_reduction"] == 0.5
    )
    with pytest.raises(ValueError):
        paired(rows[:1], tasks=1, repeats=1)
