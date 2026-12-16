from importlib.metadata import version
from .BrowserToolkit import BrowserToolkit as BrowserToolkit

__version__ = version("swarmauri_toolkit_browser")
from .BrowserToolkit import BrowserNavigateTool as BrowserNavigateTool
from .BrowserToolkit import BrowserBackTool as BrowserBackTool
from .BrowserToolkit import BrowserForwardTool as BrowserForwardTool
from .BrowserToolkit import BrowserReloadTool as BrowserReloadTool
from .BrowserToolkit import BrowserSnapshotTool as BrowserSnapshotTool
from .BrowserToolkit import BrowserScreenshotTool as BrowserScreenshotTool
from .BrowserToolkit import BrowserGetTextTool as BrowserGetTextTool
from .BrowserToolkit import BrowserGetTitleTool as BrowserGetTitleTool
from .BrowserToolkit import BrowserClickTool as BrowserClickTool
from .BrowserToolkit import BrowserFillTool as BrowserFillTool
from .BrowserToolkit import BrowserSelectTool as BrowserSelectTool
from .BrowserToolkit import BrowserCheckTool as BrowserCheckTool
from .BrowserToolkit import BrowserHoverTool as BrowserHoverTool
from .BrowserToolkit import BrowserPressTool as BrowserPressTool
from .BrowserToolkit import BrowserTypeTool as BrowserTypeTool
from .BrowserToolkit import BrowserScrollTool as BrowserScrollTool
from .BrowserToolkit import BrowserDragTool as BrowserDragTool
from .BrowserToolkit import BrowserWaitForTool as BrowserWaitForTool
from .BrowserToolkit import BrowserListTabsTool as BrowserListTabsTool
from .BrowserToolkit import BrowserOpenTabTool as BrowserOpenTabTool
from .BrowserToolkit import BrowserSwitchTabTool as BrowserSwitchTabTool
from .BrowserToolkit import BrowserCloseTabTool as BrowserCloseTabTool
from .BrowserToolkit import BrowserUploadTool as BrowserUploadTool
from .BrowserToolkit import BrowserDownloadTool as BrowserDownloadTool
from .BrowserToolkit import BrowserHandleDialogTool as BrowserHandleDialogTool
