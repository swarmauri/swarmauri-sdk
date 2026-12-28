"""Pop runtime errors."""


class PoPError(Exception):
    """Base class for PoP verification errors."""


class PoPParseError(PoPError):
    """Raised when a proof artefact cannot be parsed."""


class PoPBindingError(PoPError):
    """Raised when proof confirmation data does not match the access token."""


class PoPVerificationError(PoPError):
    """Raised when a proof fails semantic or cryptographic checks."""
