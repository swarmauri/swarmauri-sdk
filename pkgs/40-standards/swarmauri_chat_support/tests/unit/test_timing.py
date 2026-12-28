import pytest

from swarmauri_chat_support import timing


@pytest.mark.unit
def test_duration_survives_exception(monkeypatch):
    ticks = iter((4.0, 5.5))
    monkeypatch.setattr(timing.time, "perf_counter", lambda: next(ticks))
    with pytest.raises(RuntimeError), timing.DurationManager() as timer:
        raise RuntimeError("transport stopped")
    assert timer.duration == 1.5
