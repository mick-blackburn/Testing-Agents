"""Shared Playwright navigation actions."""


async def goto_home(page):
    await page.goto("/")


async def goto_module(page, module_path: str):
    await page.goto(module_path)


async def wait_for_queue(page, queue_name: str):
    await page.get_by_text(queue_name).wait_for()
