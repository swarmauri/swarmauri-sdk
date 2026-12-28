from swarmauri_browser_playwright import PlaywrightBrowser


async def inspect(url):
    # Install the engine once with playwright install chromium.
    async with PlaywrightBrowser() as browser:
        page = await browser.open(url)
        return await page.snapshot()
