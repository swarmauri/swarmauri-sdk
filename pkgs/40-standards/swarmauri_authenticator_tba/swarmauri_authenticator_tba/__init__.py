from importlib.metadata import PackageNotFoundError, version

from .TbaAuthenticator import TbaAuthenticator as TbaAuthenticator

try:
    __version__ = version("swarmauri_authenticator_tba")
except PackageNotFoundError:
    __version__ = "0.11.0"
