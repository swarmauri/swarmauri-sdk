"""TrustAsiaCertService public API."""

from importlib.metadata import version

from .TrustAsiaCertService import TrustAsiaCertService

__version__ = version("swarmauri_certservice_trustasia")
__all__ = ["TrustAsiaCertService", "__version__"]
