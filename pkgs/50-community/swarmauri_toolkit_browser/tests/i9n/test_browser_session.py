"""Run the entire toolkit against a disposable local Chrome document."""

import asyncio
from importlib.resources import files
import os
import pytest
from swarmauri_browser_playwright import PlaywrightBrowser
from swarmauri_browser_extension import ExtensionBrowser
from swarmauri_client_webmcp import WebMCPClient
from swarmauri_toolkit_browser import BrowserToolkit
from swarmauri_toolkit_browser.BrowserToolkit import TOOLS
from swarmauri_toolkit_client import ClientToolkit


@pytest.mark.i9n
@pytest.mark.skipif(
    not os.getenv("SWARMAURI_CHROME"), reason="Set SWARMAURI_CHROME"
)
def test_browser_session(tmp_path):
    first = tmp_path / "first.html"
    first.write_text("""<title>Test</title>
    <input><input type="checkbox"><select><option>Yes</option></select>
    <input type="file"><button onclick="alert('test')">Alert</button>
    <a download="test.txt" href="data:text/plain,hello">Save</a>""")
    second = tmp_path / "second.html"
    second.write_text("<title>Second</title>")

    async def run():
        async with PlaywrightBrowser(
            channel=os.environ["SWARMAURI_CHROME"]
        ) as browser:
            page = await browser.open(first.as_uri())
            actions = {t.model_fields["remote_name"].default for t in TOOLS}
            toolkit = BrowserToolkit(page=page, actions=actions)
            used = set()

            async def call(action, **kw):
                used.add(action)
                return await toolkit.tools["browser_" + action].acall(**kw)

            await call("navigate", url=second.as_uri())
            await call("back")
            assert await call("get_title") == "Test"
            await call("forward")
            assert await call("get_title") == "Second"
            await call("back")
            await call("reload")
            assert "Alert" in await call("get_text")
            assert await call("screenshot")
            snapshot = await call("snapshot")
            field, box, select, upload, alert, save = [
                e["ref"] for e in snapshot["elements"]
            ]
            await call("wait_for", ref=field)
            await call("fill", ref=field, value="ab")
            await call("press", key="End")
            await call("type", text="c")
            assert (
                await page.evaluate("document.querySelector('input').value")
                == "abc"
            )
            await call("select", ref=select, value="Yes")
            await call("check", ref=box)
            await call("hover", ref=field)
            await call("drag", ref=field, target=box)
            await call("scroll", delta=10)
            await call("upload", ref=upload, path=str(second))
            saved = tmp_path / "saved.txt"
            await call("download", ref=save, path=str(saved))
            assert saved.read_text() == "hello"
            await call("handle_dialog", accept=False)
            await call("click", ref=alert)
            bridge = (
                files("swarmauri_browser_extension")
                .joinpath("bridge.js")
                .read_text()
            )
            await page.evaluate(
                "()=>{"
                + bridge.replace("export function", "function")
                + ";window.dispatch=createHandler(7)}"
            )

            async def request(message):
                return await page.evaluate(
                    "msg=>window.dispatch(msg)", message
                )

            async with ExtensionBrowser(request=request) as extension:
                tab = await (await extension.new_context(tab_id=7)).new_page()
                assert await tab.perform("get_title") == "Test"
            await page.evaluate("""()=>{
                const context=Object.assign(new EventTarget(),{
                    getTools:()=>[{name:"title"}],
                    executeTool:()=>document.title
                });
                Object.defineProperty(document,"modelContext",{value:context});
            }""")
            client = WebMCPClient(page=page)
            remote = ClientToolkit(client=client)
            await remote.discover()
            assert await remote.tools["title"].acall() == "Test"
            await call("open_tab", url=second.as_uri())
            assert len(await call("list_tabs")) == 2
            with pytest.raises(ValueError):
                await remote.tools["title"].acall()
            await client.close()
            await call("switch_tab", index=0)
            await call("close_tab")
            assert await call("get_title") == "Second"
            assert used == actions

    asyncio.run(run())
