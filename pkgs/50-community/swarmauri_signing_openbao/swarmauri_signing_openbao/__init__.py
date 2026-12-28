"""OpenBao Transit adapter for Swarmauri signing."""

from importlib.metadata import version

from .OpenBaoSigner import OpenBaoSigner

__version__ = version("swarmauri_signing_openbao")
__all__ = ["OpenBaoSigner", "__version__"]
