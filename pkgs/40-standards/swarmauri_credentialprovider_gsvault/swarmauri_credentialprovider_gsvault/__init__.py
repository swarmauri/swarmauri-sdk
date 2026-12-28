from importlib.metadata import PackageNotFoundError, version

from .GSvaultCredentialProvider import (
    GSvaultCredentialProvider as GSvaultCredentialProvider,
)

try:
    __version__ = version("swarmauri_credentialprovider_gsvault")
except PackageNotFoundError:
    __version__ = "0.11.0"
