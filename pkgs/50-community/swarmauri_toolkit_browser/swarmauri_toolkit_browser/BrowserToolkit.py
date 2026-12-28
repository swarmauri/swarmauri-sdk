from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
from swarmauri_toolkit_client import ClientTool
from swarmauri_toolkit_client.ClientToolkit import _parameters, validate
from swarmauri_tooldefinition_default import ToolDefinition


class BrowserTool(ClientTool):
    def __init__(self, *, page=None, **kwargs):
        super().__init__(**kwargs)
        self._client = page
        self.parameters = _parameters(
            ToolDefinition(
                self.name, self.remote_name, input_schema=self.input_schema
            )
        )

    async def _invoke(self, arguments):
        validate(self.input_schema, arguments)
        return await self._client.perform(self.remote_name, **arguments)


@ComponentBase.register_type(ToolBase, "BrowserNavigateTool")
class BrowserNavigateTool(BrowserTool):
    type: Literal["BrowserNavigateTool"] = "BrowserNavigateTool"
    name: str = "browser_navigate"
    remote_name: Literal["navigate"] = "navigate"
    description: str = "Navigate in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"url": {"type": "string"}},
        "required": ["url"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserBackTool")
class BrowserBackTool(BrowserTool):
    type: Literal["BrowserBackTool"] = "BrowserBackTool"
    name: str = "browser_back"
    remote_name: Literal["back"] = "back"
    description: str = "Back in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserForwardTool")
class BrowserForwardTool(BrowserTool):
    type: Literal["BrowserForwardTool"] = "BrowserForwardTool"
    name: str = "browser_forward"
    remote_name: Literal["forward"] = "forward"
    description: str = "Forward in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserReloadTool")
class BrowserReloadTool(BrowserTool):
    type: Literal["BrowserReloadTool"] = "BrowserReloadTool"
    name: str = "browser_reload"
    remote_name: Literal["reload"] = "reload"
    description: str = "Reload in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserSnapshotTool")
class BrowserSnapshotTool(BrowserTool):
    type: Literal["BrowserSnapshotTool"] = "BrowserSnapshotTool"
    name: str = "browser_snapshot"
    remote_name: Literal["snapshot"] = "snapshot"
    description: str = (
        "Read visible controls and replace all previous element references"
    )
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserScreenshotTool")
class BrowserScreenshotTool(BrowserTool):
    type: Literal["BrowserScreenshotTool"] = "BrowserScreenshotTool"
    name: str = "browser_screenshot"
    remote_name: Literal["screenshot"] = "screenshot"
    description: str = "Screenshot in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserGetTextTool")
class BrowserGetTextTool(BrowserTool):
    type: Literal["BrowserGetTextTool"] = "BrowserGetTextTool"
    name: str = "browser_get_text"
    remote_name: Literal["get_text"] = "get_text"
    description: str = "Get text in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserGetTitleTool")
class BrowserGetTitleTool(BrowserTool):
    type: Literal["BrowserGetTitleTool"] = "BrowserGetTitleTool"
    name: str = "browser_get_title"
    remote_name: Literal["get_title"] = "get_title"
    description: str = "Get title in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserClickTool")
class BrowserClickTool(BrowserTool):
    type: Literal["BrowserClickTool"] = "BrowserClickTool"
    name: str = "browser_click"
    remote_name: Literal["click"] = "click"
    description: str = "Click in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}},
        "required": ["ref"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserFillTool")
class BrowserFillTool(BrowserTool):
    type: Literal["BrowserFillTool"] = "BrowserFillTool"
    name: str = "browser_fill"
    remote_name: Literal["fill"] = "fill"
    description: str = "Fill in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}, "value": {"type": "string"}},
        "required": ["ref", "value"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserSelectTool")
class BrowserSelectTool(BrowserTool):
    type: Literal["BrowserSelectTool"] = "BrowserSelectTool"
    name: str = "browser_select"
    remote_name: Literal["select"] = "select"
    description: str = "Select in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}, "value": {"type": "string"}},
        "required": ["ref", "value"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserCheckTool")
class BrowserCheckTool(BrowserTool):
    type: Literal["BrowserCheckTool"] = "BrowserCheckTool"
    name: str = "browser_check"
    remote_name: Literal["check"] = "check"
    description: str = "Check in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}},
        "required": ["ref"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserHoverTool")
class BrowserHoverTool(BrowserTool):
    type: Literal["BrowserHoverTool"] = "BrowserHoverTool"
    name: str = "browser_hover"
    remote_name: Literal["hover"] = "hover"
    description: str = "Hover in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}},
        "required": ["ref"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserPressTool")
class BrowserPressTool(BrowserTool):
    type: Literal["BrowserPressTool"] = "BrowserPressTool"
    name: str = "browser_press"
    remote_name: Literal["press"] = "press"
    description: str = "Press in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"key": {"type": "string"}},
        "required": ["key"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserTypeTool")
class BrowserTypeTool(BrowserTool):
    type: Literal["BrowserTypeTool"] = "BrowserTypeTool"
    name: str = "browser_type"
    remote_name: Literal["type"] = "type"
    description: str = "Type in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"text": {"type": "string"}},
        "required": ["text"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserScrollTool")
class BrowserScrollTool(BrowserTool):
    type: Literal["BrowserScrollTool"] = "BrowserScrollTool"
    name: str = "browser_scroll"
    remote_name: Literal["scroll"] = "scroll"
    description: str = "Scroll in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"delta": {"type": "number"}},
        "required": ["delta"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserDragTool")
class BrowserDragTool(BrowserTool):
    type: Literal["BrowserDragTool"] = "BrowserDragTool"
    name: str = "browser_drag"
    remote_name: Literal["drag"] = "drag"
    description: str = "Drag in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {
            "ref": {"type": "string"},
            "target": {"type": "string"},
        },
        "required": ["ref", "target"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserWaitForTool")
class BrowserWaitForTool(BrowserTool):
    type: Literal["BrowserWaitForTool"] = "BrowserWaitForTool"
    name: str = "browser_wait_for"
    remote_name: Literal["wait_for"] = "wait_for"
    description: str = "Wait for in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}},
        "required": ["ref"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserListTabsTool")
class BrowserListTabsTool(BrowserTool):
    type: Literal["BrowserListTabsTool"] = "BrowserListTabsTool"
    name: str = "browser_list_tabs"
    remote_name: Literal["list_tabs"] = "list_tabs"
    description: str = "List tabs in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserOpenTabTool")
class BrowserOpenTabTool(BrowserTool):
    type: Literal["BrowserOpenTabTool"] = "BrowserOpenTabTool"
    name: str = "browser_open_tab"
    remote_name: Literal["open_tab"] = "open_tab"
    description: str = "Open tab in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"url": {"type": "string"}},
        "required": ["url"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserSwitchTabTool")
class BrowserSwitchTabTool(BrowserTool):
    type: Literal["BrowserSwitchTabTool"] = "BrowserSwitchTabTool"
    name: str = "browser_switch_tab"
    remote_name: Literal["switch_tab"] = "switch_tab"
    description: str = "Select a tab by zero-based index"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"index": {"type": "integer"}},
        "required": ["index"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserCloseTabTool")
class BrowserCloseTabTool(BrowserTool):
    type: Literal["BrowserCloseTabTool"] = "BrowserCloseTabTool"
    name: str = "browser_close_tab"
    remote_name: Literal["close_tab"] = "close_tab"
    description: str = "Close tab in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserUploadTool")
class BrowserUploadTool(BrowserTool):
    type: Literal["BrowserUploadTool"] = "BrowserUploadTool"
    name: str = "browser_upload"
    remote_name: Literal["upload"] = "upload"
    description: str = "Upload in the active browser session"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}, "path": {"type": "string"}},
        "required": ["ref", "path"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserDownloadTool")
class BrowserDownloadTool(BrowserTool):
    type: Literal["BrowserDownloadTool"] = "BrowserDownloadTool"
    name: str = "browser_download"
    remote_name: Literal["download"] = "download"
    description: str = "Click a download link and save to the specified path"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"ref": {"type": "string"}, "path": {"type": "string"}},
        "required": ["ref", "path"],
        "additionalProperties": False,
    }


@ComponentBase.register_type(ToolBase, "BrowserHandleDialogTool")
class BrowserHandleDialogTool(BrowserTool):
    type: Literal["BrowserHandleDialogTool"] = "BrowserHandleDialogTool"
    name: str = "browser_handle_dialog"
    remote_name: Literal["handle_dialog"] = "handle_dialog"
    description: str = "Arm the next dialog for acceptance or dismissal"
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": {"accept": {"type": "boolean"}},
        "required": ["accept"],
        "additionalProperties": False,
    }


TOOLS = (
    BrowserNavigateTool,
    BrowserBackTool,
    BrowserForwardTool,
    BrowserReloadTool,
    BrowserSnapshotTool,
    BrowserScreenshotTool,
    BrowserGetTextTool,
    BrowserGetTitleTool,
    BrowserClickTool,
    BrowserFillTool,
    BrowserSelectTool,
    BrowserCheckTool,
    BrowserHoverTool,
    BrowserPressTool,
    BrowserTypeTool,
    BrowserScrollTool,
    BrowserDragTool,
    BrowserWaitForTool,
    BrowserListTabsTool,
    BrowserOpenTabTool,
    BrowserSwitchTabTool,
    BrowserCloseTabTool,
    BrowserUploadTool,
    BrowserDownloadTool,
    BrowserHandleDialogTool,
)
RESTRICTED = {"upload", "download", "handle_dialog"}


@ComponentBase.register_type(ToolkitBase, "BrowserToolkit")
class BrowserToolkit(ToolkitBase):
    type: Literal["BrowserToolkit"] = "BrowserToolkit"

    def __init__(self, *, page, actions=None, **kwargs):
        super().__init__(**kwargs)
        known = {t.model_fields["remote_name"].default: t for t in TOOLS}
        enabled = set(known) - RESTRICTED if actions is None else set(actions)
        if enabled - known.keys():
            raise ValueError("Unknown browser actions")
        supported = getattr(page, "actions", known)
        for name, tool in known.items():
            if name in enabled and name in supported:
                self.add_tool(tool(page=page))
