from importlib.metadata import PackageNotFoundError, version

from .CryptwalkSigning import CryptwalkSigning as CryptwalkSigning

try:
    __version__ = version("swarmauri_signing_cryptwalk")
except PackageNotFoundError:
    __version__ = "0.11.0"
