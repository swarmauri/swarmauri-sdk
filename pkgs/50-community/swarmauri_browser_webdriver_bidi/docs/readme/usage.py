from swarmauri_browser_webdriver_bidi import WebDriverBiDiBrowser


async def title(client, url):
    async with WebDriverBiDiBrowser(client=client) as browser:
        page = await browser.open(url)
        return await page.perform("get_title")
