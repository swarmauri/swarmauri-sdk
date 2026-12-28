"""OpenBaoCertService public API."""

from importlib.metadata import version

from .OpenBaoCertService import OpenBaoCertService

__version__ = version("swarmauri_certservice_openbao")
__all__ = ["OpenBaoCertService", "__version__"]
