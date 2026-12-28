from swarmauri_toolkit_browser import BrowserToolkit


async def inspect(page):
    toolkit = BrowserToolkit(page=page, actions=["snapshot"])
    return await toolkit.tools["browser_snapshot"].acall()
