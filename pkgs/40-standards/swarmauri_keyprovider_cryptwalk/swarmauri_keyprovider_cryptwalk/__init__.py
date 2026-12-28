from importlib.metadata import PackageNotFoundError, version

from .CryptwalkKeyProvider import CryptwalkKeyProvider as CryptwalkKeyProvider

try:
    __version__ = version("swarmauri_keyprovider_cryptwalk")
except PackageNotFoundError:
    __version__ = "0.11.0"
