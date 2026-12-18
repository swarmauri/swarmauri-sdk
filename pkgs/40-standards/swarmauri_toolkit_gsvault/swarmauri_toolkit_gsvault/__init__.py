from importlib.metadata import PackageNotFoundError, version

from .GSvaultToolkit import GSvaultToolkit as GSvaultToolkit

try:
    __version__ = version("swarmauri_toolkit_gsvault")
except PackageNotFoundError:
    __version__ = "0.11.0"

from .tools import VaultAuthenticateTool as VaultAuthenticateTool
from .tools import VaultAuthorizedRequestTool as VaultAuthorizedRequestTool
from .tools import VaultBrowserLoginTool as VaultBrowserLoginTool
from .tools import VaultLoginTool as VaultLoginTool
from .tools import VaultLogoutTool as VaultLogoutTool
from .tools import VaultSessionTool as VaultSessionTool
from .tools import VaultSignTool as VaultSignTool
from .tools import VaultSSHTool as VaultSSHTool
from .tools import VaultStatusTool as VaultStatusTool
