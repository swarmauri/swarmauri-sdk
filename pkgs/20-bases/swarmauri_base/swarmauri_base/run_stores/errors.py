"""Run stores runtime errors."""


class RunConflictError(RuntimeError):
    """The run already exists or its expected revision could not be saved."""
