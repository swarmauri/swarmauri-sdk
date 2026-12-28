from swarmauri_browser_cdp import CDPBrowser


async def title(client, url):
    async with CDPBrowser(client=client) as browser:
        page = await browser.open(url)
        return await page.perform("get_title")
