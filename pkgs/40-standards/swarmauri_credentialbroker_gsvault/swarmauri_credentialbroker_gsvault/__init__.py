from importlib.metadata import PackageNotFoundError, version

from .GSvaultCredentialBroker import (
    GSvaultCredentialBroker as GSvaultCredentialBroker,
)

try:
    __version__ = version("swarmauri_credentialbroker_gsvault")
except PackageNotFoundError:
    __version__ = "0.11.0"
