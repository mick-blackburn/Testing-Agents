"""Procurement requisition Playwright actions.

All requisition UI interactions must use this module.
"""


async def search_requisition(page, tracking_value: str):
    await page.get_by_placeholder("Search").fill(tracking_value)
    await page.keyboard.press("Enter")


async def open_requisition(page, tracking_value: str):
    await search_requisition(page, tracking_value)
    await page.get_by_text(tracking_value).first.click()


async def submit_requisition(page):
    await page.get_by_role("button", name="Submit").click()


async def approve_requisition(page):
    await page.get_by_role("button", name="Approve").click()
