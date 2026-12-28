"""C2paCertService public API."""

from importlib.metadata import version

from .C2paCertService import C2paCertService

__version__ = version("swarmauri_certs_c2pa")
__all__ = ["C2paCertService", "__version__"]
