"""Tasks runtime errors."""


class TaskConflictError(RuntimeError):
    """Reject an insert conflict or stale task revision."""
