from .VaultAuthenticateTool import VaultAuthenticateTool
from .VaultAuthorizedRequestTool import VaultAuthorizedRequestTool
from .VaultBrowserLoginTool import VaultBrowserLoginTool
from .VaultLoginTool import VaultLoginTool
from .VaultLogoutTool import VaultLogoutTool
from .VaultSessionTool import VaultSessionTool
from .VaultSignTool import VaultSignTool
from .VaultSSHTool import VaultSSHTool
from .VaultStatusTool import VaultStatusTool

ACTIONS = {
    "login": VaultLoginTool,
    "logout": VaultLogoutTool,
    "authenticate": VaultAuthenticateTool,
    "browser_login": VaultBrowserLoginTool,
    "ssh": VaultSSHTool,
    "sign": VaultSignTool,
    "authorized_request": VaultAuthorizedRequestTool,
    "session": VaultSessionTool,
    "status": VaultStatusTool,
}
