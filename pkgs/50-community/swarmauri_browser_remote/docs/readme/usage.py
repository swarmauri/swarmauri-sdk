from swarmauri_browser_remote import RemoteBrowser


async def title(endpoint, url):
    async with RemoteBrowser(endpoint=endpoint) as browser:
        page = await browser.open(url)
        return await page.perform("get_title")
