"""Keep live WebMCP tools in the document that registered them."""

from typing import Literal, Any
from uuid import uuid4
from pydantic import PrivateAttr
from swarmauri_base.clients import ClientBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.tools.IToolDiscovery import IToolDiscovery
from swarmauri_core.tools.IToolInvocation import IToolInvocation
from swarmauri_core.tools.IToolChanges import IToolChanges
from swarmauri_tooldefinition_default import ToolDefinition

_DISCOVER = """async () => {
 const context = document.modelContext;
 if (!context?.getTools || !context.executeTool)
 throw Error("WebMCP unavailable");
 const catalog = {context, dirty:false, origin:location.origin};
 catalog.changed = () => catalog.dirty = true;
 context.addEventListener?.("toolchange", catalog.changed);
 try {catalog.tools = await context.getTools();return catalog;}
 catch(e){context.removeEventListener?.("toolchange",catalog.changed);throw e;}
}"""


@ComponentBase.register_type(ClientBase, "WebMCPClient")
class WebMCPClient(ClientBase, IToolDiscovery, IToolInvocation, IToolChanges):
    type: Literal["WebMCPClient"] = "WebMCPClient"
    _source: Any = PrivateAttr(None)
    _page: Any = PrivateAttr()
    _handle: Any = PrivateAttr(None)
    _refs: dict[str, int] = PrivateAttr(default_factory=dict)

    def __init__(self, *, page, **kwargs):
        super().__init__(**kwargs)
        self._page = page

    def supports(self):
        return frozenset({"discovery", "invocation", "changes"})

    async def available(self):
        return await self._page.evaluate(
            "() => !!(document.modelContext?.getTools && "
            "document.modelContext.executeTool)"
        )

    async def close(self):
        handle, self._handle = self._handle, None
        self._refs.clear()
        if handle is not None:
            try:
                await handle.evaluate(
                    "c=>c.context.removeEventListener?.('toolchange',c.changed)"
                )
            except Exception:
                # A navigation can have already disposed the entire JS realm.
                pass
            finally:
                await handle.dispose()

    async def list_tools(self):
        await self.close()
        self._source = getattr(self._page, "raw", self._page)
        self._handle = await self._source.evaluate_handle(_DISCOVER)
        items = await self._handle.evaluate("""c=>c.tools.map(t=>{
            const meta=t.naturalLanguageProperties??t;
            return {name:t.name,description:meta.description??'',
schema:meta.inputSchema,output:meta.outputSchema}
        })""")
        definitions = []
        for index, item in enumerate(items):
            ref = uuid4().hex
            self._refs[ref] = index
            definitions.append(
                ToolDefinition(
                    item["name"],
                    ref,
                    item["description"],
                    item.get("schema") or {"type": "object"},
                    item.get("output"),
                )
            )
        return definitions

    async def changed(self):
        if self._handle is None or self._source is not getattr(
            self._page, "raw", self._page
        ):
            return True
        try:
            return await self._handle.evaluate(
                "c=>c.dirty || c.context!==document.modelContext"
            )
        except Exception:
            return True

    async def call_tool(self, reference, arguments):
        if reference not in self._refs or self._source is not getattr(
            self._page, "raw", self._page
        ):
            raise ValueError("Stale WebMCP reference")
        return await self._handle.evaluate(
            """(c,{index,args})=>{
            if(c.dirty||c.context!==document.modelContext||
location.origin!==c.origin)
throw Error('Stale WebMCP reference');
            return c.context.executeTool(c.tools[index],args)
        }""",
            {"index": self._refs[reference], "args": arguments},
        )
