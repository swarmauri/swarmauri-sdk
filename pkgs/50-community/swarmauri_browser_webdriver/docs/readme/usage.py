from swarmauri_browser_webdriver import WebDriverBrowser


async def title(client, url):
    async with WebDriverBrowser(client=client) as browser:
        page = await browser.open(url)
        return await page.perform("get_title")
