"""Delegation runtime errors."""


class GrantConflictError(RuntimeError):
    """Reject a duplicate grant or stale revision."""
