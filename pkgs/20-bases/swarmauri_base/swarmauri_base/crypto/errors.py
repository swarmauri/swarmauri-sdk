"""Crypto runtime errors."""


class KmsError(Exception):
    """Base class for KMS/crypto errors."""


class NotFound(KmsError):
    pass


class Disabled(KmsError):
    pass


class PermissionDenied(KmsError):
    pass


class UnsupportedAlgorithm(KmsError):
    pass


class InvalidState(KmsError):
    pass


class IntegrityError(KmsError):
    pass
