"""DigiCertCertService public API."""

from importlib.metadata import version

from .DigiCertCertService import DigiCertCertService

__version__ = version("swarmauri_certservice_digicert")
__all__ = ["DigiCertCertService", "__version__"]
