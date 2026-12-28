"""SslComCertService public API."""

from importlib.metadata import version

from .SslComCertService import SslComCertService

__version__ = version("swarmauri_certservice_sslcom")
__all__ = ["SslComCertService", "__version__"]
