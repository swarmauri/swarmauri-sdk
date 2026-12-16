from swarmauri_browser_extension import ExtensionBrowser


async def title(request, tab_id):
    async with ExtensionBrowser(request=request) as browser:
        context = await browser.new_context(tab_id=tab_id)
        page = await context.new_page()
        return await page.perform("get_title")
