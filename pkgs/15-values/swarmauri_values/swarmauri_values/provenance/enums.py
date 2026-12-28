from enum import StrEnum


class Status(StrEnum):
    ABSENT = "absent"
    INVALID = "invalid"
    VALID_UNTRUSTED = "valid_untrusted"
    TRUSTED = "trusted"
    INDETERMINATE = "indeterminate"
    UNSUPPORTED = "unsupported"
