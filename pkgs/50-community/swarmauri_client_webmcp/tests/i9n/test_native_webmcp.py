"""Use an isolated Chrome process and the native document API."""

import asyncio
import json
import os
import pytest
from playwright.async_api import async_playwright
from swarmauri_client_webmcp import WebMCPClient


@pytest.mark.i9n
@pytest.mark.skipif(
    not os.getenv("SWARMAURI_NATIVE_WEBMCP"),
    reason="Requires a Chrome build with WebMCP testing support",
)
def test_native_document():
    async def exercise():
        async with async_playwright() as driver:
            async with await driver.chromium.launch(
                channel="chrome",
                args=[
                    "--enable-features=WebMCPTesting",
                    "--enable-blink-features=WebMCP,WebMCPTesting",
                ],
            ) as browser:
                page = await browser.new_page()
                await page.route(
                    "https://example.test/**",
                    lambda route: route.fulfill(
                        content_type="text/html", body="<title>test</title>"
                    ),
                )
                await page.goto("https://example.test/")
                client = WebMCPClient(page=page)
                assert await client.available()
                await page.evaluate("""()=>{
                    const target=window.toolManager||document.modelContext;
                    target.registerTool({
                        name:'echo', description:'Echo text',
                        inputSchema:{
                            type:'object',properties:{text:{type:'string'}}
                        },
                        execute:async args=>({
                            content:[{type:'text',text:args.text}]
                        })
                    })
                }""")
                try:
                    (tool,) = await client.list_tools()
                    assert tool.name == "echo"
                    result = await client.call_tool(
                        tool.reference, {"text": "hello"}
                    )
                    if isinstance(result, str):
                        result = json.loads(result)
                    assert result["content"][0]["text"] == "hello"
                finally:
                    await client.close()

    asyncio.run(exercise())
