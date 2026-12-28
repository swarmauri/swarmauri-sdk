"""TrufoCertService public API."""

from importlib.metadata import version

from .assertion import instance_assertion
from .TrufoCertService import TrufoCertService

__version__ = version("swarmauri_certservice_trufo")
__all__ = ["instance_assertion", "TrufoCertService", "__version__"]
