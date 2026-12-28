from enum import Enum


class EnrollmentStatus(str, Enum):
    PENDING = "pending"
    ISSUED = "issued"
    DENIED = "denied"
    FAILED = "failed"
