from importlib.metadata import PackageNotFoundError, version

from .CryptwalkCrypto import CryptwalkCrypto as CryptwalkCrypto

try:
    __version__ = version("swarmauri_crypto_cryptwalk")
except PackageNotFoundError:
    __version__ = "0.11.0"
