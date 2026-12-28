from importlib.metadata import PackageNotFoundError, version

from .GSvaultVault import GSvaultVault as GSvaultVault

try:
    __version__ = version("swarmauri_vault_gsvault")
except PackageNotFoundError:
    __version__ = "0.11.0"
