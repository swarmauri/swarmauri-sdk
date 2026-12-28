from enum import StrEnum


class Outcome(StrEnum):
    COMPLETED = "completed"
    DENIED = "denied"
    UNSUPPORTED = "unsupported"
    EXPIRED = "expired"
    APPROVAL_REQUIRED = "approval_required"
    SELECTION_REQUIRED = "selection_required"
