import subprocess
import sys
import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    "args,asked", [(["--deny"], True), (["--stock", "1"], False)]
)
def test_rejection_or_insufficient_stock_blocks_packing(args, asked):
    run = subprocess.run(
        [sys.executable, "-m", "swarmauri_demo_supervisor_agent", *args],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    assert "Inventory worker" in run.stdout
    assert "Packing worker" not in run.stdout
    assert ("approve Allow" in run.stdout) == asked
    assert run.stdout.strip().endswith("stopped")


@pytest.mark.unit
def test_supervisor_routes_last_units_to_reservation():
    run = subprocess.run(
        [
            sys.executable,
            "-m",
            "swarmauri_demo_supervisor_agent",
            "--stock",
            "3",
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    assert "Reservation worker" in run.stdout
    assert "Packing worker" not in run.stdout
    assert "Decision start fulfill reserve" in run.stdout
    assert run.stdout.strip().endswith("completed")
