from swarmauri_browser_selenium import SeleniumBrowser


async def title(url):
    async with SeleniumBrowser(engine="Firefox") as browser:
        page = await browser.open(url)
        return await page.get_title()
