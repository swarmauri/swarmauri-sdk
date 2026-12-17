"""Admission control for the local-only pilot. No post-hoc spend checks."""

from threading import Lock

MAX_TOKENS = 1000
MAX_SESSIONS = 5


def reject_unbounded_cli():
    raise RuntimeError(
        f"Codex exec cannot enforce {MAX_TOKENS} total tokens. "
        "Model execution disabled. Use the local benchmark."
    )


class LocalPilot:
    """Count starts atomically across workers, including errors and retries."""

    def __init__(self):
        self._lock = Lock()
        self._started = 0

    def start(self, *, tokens=0):
        if type(tokens) is not int or not 0 <= tokens <= MAX_TOKENS:
            raise ValueError("Invalid session token budget")
        if tokens:
            reject_unbounded_cli()
        with self._lock:
            if self._started >= MAX_SESSIONS:
                raise RuntimeError("Five-session pilot exhausted")
            self._started += 1
            return self._started
