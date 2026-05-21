"""AP invoice Playwright actions.

All AP UI interactions must use this module.
"""


async def search_invoice(page, tracking_value: str):
    """Generic AP search action.

    Do not use this for AP Non-PO creation flows. Those flows are restricted
    to AP Tasks > New Invoices and must use queue-scoped actions.
    """
    await page.get_by_placeholder("Search").fill(tracking_value)
    await page.keyboard.press("Enter")


async def open_invoice(page, tracking_value: str):
    await search_invoice(page, tracking_value)
    await page.get_by_text(tracking_value).first.click()


async def submit_invoice(page):
    await page.get_by_role("button", name="Submit").click()


async def approve_invoice(page):
    await page.get_by_role("button", name="Approve").click()


async def open_new_invoices_queue(page):
    """Open AP Tasks > New Invoices queue."""
    await page.get_by_text("AP Tasks").first.click()
    await page.get_by_text("New Invoices").first.click()


async def assert_new_invoices_context(page):
    """Fail closed unless execution is in AP Tasks > New Invoices.

    This is the rigid queue guard for AP Non-PO execution.
    """
    new_invoices = page.get_by_text("New Invoices").first
    if await new_invoices.count() == 0:
        raise RuntimeError(
            "queue_scope_violation: AP Tasks > New Invoices is not visible"
        )
    # The queue should be present and interactable in the active AP navigation.
    if not await new_invoices.is_visible():
        raise RuntimeError(
            "queue_scope_violation: AP Tasks > New Invoices is not the active context"
        )


async def open_case_from_new_invoices(page, case_id: str):
    """Open a case directly from AP Tasks > New Invoices only."""
    await assert_new_invoices_context(page)
    await page.get_by_text(case_id).first.click()


async def create_non_po_invoice_from_scratch(
    page,
    document_path: str,
    *,
    org: str = "",
    vendor_identifier: str = "",
    tracking_value: str = "",
):
    """Create a Non-PO invoice header and row from AP Tasks > New Invoices.

    Action contract:
    - Expected page state: already inside `AP Tasks > New Invoices`; caller must
      run `open_new_invoices_queue()` and `assert_new_invoices_context()`.
    - Inputs: staged absolute `document_path`, target `org`,
      `vendor_identifier`, and unique `tracking_value`.
    - Required data: active invoice PDF, org, vendor, and line data for at least
      one invoice row.
    - Expected output: live case/invoice ID, post-submit status, and evidence
      refs for queue context, upload, header, row, submit, and final state.
    - Failure states: missing queue context, missing/stale staged file,
      upload rejected, org/vendor/field validation failure, submit failure,
      unexpected status, or handoff proof failure.

    LIVE_UI_DISCOVERY_REQUIRED:
    A human must map the approved UAT UI path, selectors, upload control,
    mandatory fields, submit behavior, status indicator, and evidence capture
    before this action can perform live work. Do not convert this placeholder
    into success without verified UAT discovery.
    """
    raise RuntimeError(
        "LIVE_UI_DISCOVERY_REQUIRED: create_non_po_invoice_from_scratch has not been mapped against the live UAT UI"
    )
