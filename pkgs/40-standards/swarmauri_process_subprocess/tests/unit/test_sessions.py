import os
import sys
import time

import pytest
from swarmauri_processrecords_default import ProcessRequest
from swarmauri_process_subprocess import SubprocessBackend

pytestmark = pytest.mark.unit


def collect(backend, handle):
    cursor = 0
    events = []
    for _ in range(10):
        page = backend.read(handle, after=cursor, wait=1)
        cursor = page.cursor
        events.extend(page.events)
        if events and events[-1].kind == "exit":
            backend.release(handle)
            return events
    pytest.fail("No terminal process event")


def process_tree(marker):
    child = """
import pathlib
import signal
import sys
import time

marker = pathlib.Path(sys.argv[1])

def stop(*_):
    marker.write_text("stopped")
    raise SystemExit(0)

signal.signal(signal.SIGTERM, stop)
marker.with_suffix(".ready").write_text("ready")
time.sleep(60)
"""
    parent = """
import subprocess
import sys

subprocess.run([sys.executable, "-c", sys.argv[1], sys.argv[2]])
"""
    return (sys.executable, "-c", parent, child, str(marker))


def wait_for_file(path):
    for _ in range(500):
        if path.exists():
            return
        time.sleep(0.01)
    pytest.fail(f"{path.name} was not created")


def test_streams_stdin_stdout_and_stderr():
    backend = SubprocessBackend()
    handle = backend.start(
        ProcessRequest(
            (
                sys.executable,
                "-c",
                "import sys; print(input()); print('stderr', file=sys.stderr)",
            )
        )
    )
    backend.write_stdin(handle, b"hello\n", close=True)
    events = collect(backend, handle)
    assert b"hello" in b"".join(e.data for e in events if e.kind == "stdout")
    assert b"stderr" in b"".join(e.data for e in events if e.kind == "stderr")
    assert events[-1].exit_code == 0


def test_cancellation_terminates_process():
    backend = SubprocessBackend()
    handle = backend.start(
        ProcessRequest(
            (
                sys.executable,
                "-c",
                "import time; time.sleep(60)",
            )
        )
    )
    assert backend.cancel(handle)
    assert collect(backend, handle)[-1].outcome == "cancelled"


def test_timeout_terminates_process():
    backend = SubprocessBackend()
    handle = backend.start(
        ProcessRequest(
            (
                sys.executable,
                "-c",
                "import time; time.sleep(60)",
            ),
            timeout=0.2,
        )
    )
    assert collect(backend, handle)[-1].outcome == "timed_out"


@pytest.mark.skipif(os.name == "nt", reason="requires POSIX process groups")
def test_cancellation_terminates_descendants(tmp_path):
    marker = tmp_path / "descendant-stopped"
    backend = SubprocessBackend()
    handle = backend.start(ProcessRequest(process_tree(marker)))
    wait_for_file(marker.with_suffix(".ready"))

    assert backend.cancel(handle)
    assert collect(backend, handle)[-1].outcome == "cancelled"
    assert marker.read_text() == "stopped"


@pytest.mark.skipif(os.name == "nt", reason="requires POSIX process groups")
def test_timeout_terminates_descendants(tmp_path):
    marker = tmp_path / "descendant-stopped"
    backend = SubprocessBackend()
    handle = backend.start(ProcessRequest(process_tree(marker), timeout=2))

    assert collect(backend, handle)[-1].outcome == "timed_out"
    assert marker.read_text() == "stopped"


@pytest.mark.skipif(os.name != "nt", reason="Windows job objects")
@pytest.mark.parametrize("cancel", [True, False])
def test_windows_descendants_release_output_pipes(tmp_path, cancel):
    marker = tmp_path / "descendant-stopped"
    backend = SubprocessBackend()
    handle = backend.start(
        ProcessRequest(process_tree(marker), timeout=5 if cancel else 2)
    )
    wait_for_file(marker.with_suffix(".ready"))
    if cancel:
        assert backend.cancel(handle)
    # Reader threads cannot finish while the descendant owns the pipes.
    assert collect(backend, handle)[-1].outcome == (
        "cancelled" if cancel else "timed_out"
    )
