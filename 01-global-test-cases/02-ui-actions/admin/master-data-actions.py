"""Admin master data Playwright actions.

Preparation-agent master data setup must use this module.
"""


async def goto_master_data(page):
    await page.get_by_role("link", name="Admin").click()
    await page.get_by_role("link", name="Master data").click()


async def set_master_data_org(page, organisation: str = "MAIN"):
    await page.get_by_role("combobox", name="Organisation").click()
    await page.get_by_role("option", name=organisation).click()


async def filter_master_data_type(page, type_value: str = "Supplier"):
    type_filter = page.get_by_role("combobox").filter(has_text="Supplier")
    if await type_filter.count() > 0:
        await type_filter.first.click()
        await page.get_by_role("option", name=type_value).click()
        return

    # Fallback for grids where type filter is a plain input inside the Type column.
    type_input = page.get_by_role("columnheader", name="Type").locator("input")
    await type_input.fill(type_value)
    await page.keyboard.press("Enter")


async def filter_supplier_type(page):
    await filter_master_data_type(page, "Supplier")


async def set_supplier_list_option_values(page, value: str):
    dialog_fields = page.get_by_role("dialog").get_by_role("textbox")
    await dialog_fields.nth(0).fill(value)
    await dialog_fields.nth(1).fill(value)


async def goto_ereq_products(page):
    await page.get_by_role("tab", name="Admin").click()
    await page.get_by_role("button", name="Products").click()


async def open_p2p_products_list(page):
    await page.get_by_role("row", name="P2PProducts P2P Products").click()


async def create_ereq_product_in_main(
    page,
    product_code: str,
    valid_from: str = "01/01/2020",
    valid_to: str = "31/12/2099",
):
    await page.get_by_role("menuitem", name="New").click()
    await page.locator("#OrganizationSelectorButton").click()
    await page.get_by_role("cell", name="main main").click()
    await page.locator("#code").fill(product_code)
    await page.get_by_role("textbox").nth(4).fill(product_code)
    await page.locator("#gwt-uid-243").fill(valid_from)
    await page.locator("#gwt-uid-245").fill(valid_to)
    await page.get_by_role("button", name="Save").click()


async def save_master_data_record(page):
    await page.get_by_role("button", name="Save").click()
