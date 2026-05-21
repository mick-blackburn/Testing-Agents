# Local Test Results - SoftCoOps APA-001

Date: 2026-05-20  
Customer: `softcoops`  
Scenario: `APA-001 - New Non PO Invoice`  
Mode: local/offline readiness test only

## Safety Boundary

- No browser was launched.
- No login was attempted.
- No target application was contacted.
- No credentials were resolved, printed, stored, or modified.
- No live UI automation was run.

## Overall Result

Status: **LOCAL READINESS PARTIAL PASS / LIVE RUN BLOCKED**

The repo is ready for offline preflight and reporting checks. It is not yet
ready to execute the Non-PO browser test because live-run safety gates and UI
discovery blockers remain.

Important interpretation: this local test did **not** create, code, submit, or
approve an invoice. It checked whether the repository has enough configuration,
test data, dependencies, and safety controls to attempt those steps later in a
controlled browser session.

## Offline Test Step-By-Step

These are the actual local/offline steps performed:

| Local Step | What Was Performed | Result |
| --- | --- | --- |
| 1. Static Python check | Ran `safe_compile.py` across scripts, UI actions, and validation engine using a temp pycache path. | PASS |
| 2. Scenario scope check | Confirmed `run-config.yaml` scopes to `ap-automation` and `APA-001` only. | PASS |
| 3. Environment config check | Confirmed SoftCoOps URL is configured and marked as UAT-equivalent. | PASS |
| 4. Credential-reference check | Confirmed AP/DC users are mapped with external `wincred://` references. Credentials were not resolved. | PASS |
| 5. Test data check | Confirmed `ap-non-po.yaml` has org, existing case, vendor, and product identifiers. | PASS |
| 6. PDF path check | Confirmed `Demo101.pdf` exists and resolves to a safe upload workspace path. | PASS |
| 7. UI action availability check | Confirmed queue-scoped helper actions exist for New Invoices. | PARTIAL |
| 8. Live action readiness check | Confirmed `create_non_po_invoice_from_scratch` is still fail-closed. | EXPECTED BLOCK |
| 9. Browser preflight check | Confirmed the browser runner remains blocked unless explicit gates are satisfied. | EXPECTED BLOCK |
| 10. Reporting check | Synced `test-report.json` and rendered `customer-test-report.md`. | PASS |

## APA-001 Business Step Coverage

This table maps the intended Non-PO invoice journey to what the local test could
actually verify.

| Business Step | Intended Automation Behavior | Local Test Result | Evidence / Gap |
| --- | --- | --- | --- |
| Confirm target customer/scenario | Run only `softcoops` / `APA-001`. | VERIFIED OFFLINE | `run-config.yaml` contains only `ap-automation` and `APA-001`. |
| Confirm environment | Use the configured SoftCoOps UAT-equivalent URL. | VERIFIED OFFLINE | URL and `environment_type: uat` are present. |
| Confirm AP user mapping | Use AP Processor account with external credential reference. | VERIFIED OFFLINE | `Auto AP User` exists with `wincred://...`; secret was not resolved. |
| Log in to SoftCoOps | Open browser and authenticate. | NOT PERFORMED | Requires live browser and credential resolution. |
| Navigate to AP Automation | Enter the AP module. | NOT PERFORMED | Navigation selectors are not mapped in a runner. |
| Open `AP Tasks > New Invoices` | Use only the New Invoices queue; no Search queues. | CONFIG VERIFIED ONLY | `open_new_invoices_queue()` and `assert_new_invoices_context()` exist, but were not run. |
| Confirm AP user can see New Invoices | Verify queue visibility for `Auto AP User`. | NOT PERFORMED | Prior finding says access was missing once; must be checked live. |
| Create a new Non-PO invoice | Start a new invoice from New Invoices and upload/source `Demo101.pdf`. | BLOCKED | `create_non_po_invoice_from_scratch()` raises `LIVE_UI_DISCOVERY_REQUIRED`. |
| Open existing New Invoices case | Open configured case `103099` from New Invoices. | CONFIG VERIFIED ONLY | `existing_case_id: "103099"` and `open_case_from_new_invoices()` exist, but not run. |
| Upload invoice PDF | Upload/stage `Demo101.pdf`. | LOCAL PATH VERIFIED ONLY | Source PDF exists and upload workspace path is safe; browser upload not proven. |
| Code header-level values | Enter vendor/org/header fields. | NOT CONFIGURED / NOT PERFORMED | Vendor exists as `TEST-VENDOR-001`, but header field list and selectors are not mapped. |
| Code row-level values | Enter invoice line/coding values. | NOT CONFIGURED / NOT PERFORMED | Products exist, but GL/cost centre/VAT/amount/row selectors are missing. |
| Save or submit invoice | Submit/save the coded invoice. | NOT PERFORMED | Generic `submit_invoice()` exists, but full flow and required state are not mapped. |
| Send for approval | Route invoice to verifier/approver if required. | OUTSIDE CURRENT APA-001 CONFIG | Current APA-001 expects New Non-PO arrival/handoff proof, not full approval routing. Verification/approval are covered by later APA scenarios such as APA-003/APA-004. |
| Validate status/result | Confirm status such as `New Non-PO` and capture live ID. | NOT PERFORMED | Requires live UI status capture and validator mapping. |
| Capture evidence | Store screenshots/log refs, case ID, status, timing. | NOT PERFORMED | Evidence convention exists conceptually; live capture not implemented. |
| Update reports | Write result/finding/report artifacts. | VERIFIED OFFLINE | `sync_test_report.py` and `render_customer_test_report.py` pass. |

## Non-PO Coding Data Gap

The current customer data supports identifying the scenario and source invoice,
but it does not yet define a complete repeatable coding payload.

Configured now:

- Org: `AUTO`
- Existing case ID: `103099`
- Vendor: `TEST-VENDOR-001`
- Products:
  - `TEST-PROD-2WAY`
  - `TEST-PROD-3WAY`
- Invoice PDF: `Demo101.pdf`

Not yet configured:

- Header fields to enter or verify.
- GL account.
- Cost centre or accounting objects.
- VAT/tax code.
- Net/gross amount.
- Row description.
- Distribution/split rules.
- Verifier/approver route.
- Expected post-submit queue/status beyond the canonical `New Non-PO`
  expectation.

## Commands Run

| Command | Result | Notes |
| --- | --- | --- |
| `python 99-scripts/safe_compile.py` | PASS | Python files compile using a temp pycache path. |
| `python 99-scripts/upload_workspace.py --customer softcoops --scenario APA-001 --run-id LOCALTEST-CHECK` | PASS | `Demo101.pdf` exists and resolves to the allowed upload workspace path. File was not staged because this was dry-run mode. |
| `python 99-scripts/dry_run_apa001.py softcoops` | EXPECTED BLOCK | Offline dry-run passed many config checks but correctly blocked live readiness. |
| `python 99-scripts/preflight_browser_run.py --customer softcoops --scenario APA-001 --run-id LOCALTEST-CHECK` | EXPECTED BLOCK | Preflight stayed fail-closed because live confirmations and runner implementation are missing. |
| `.\.venv-playwright\Scripts\python.exe -m playwright --version` | PASS | Playwright installed: `Version 1.60.0`. |
| `python 99-scripts/sync_test_report.py softcoops` | PASS | Report JSON synced with one in-scope scenario. |
| `python 99-scripts/render_customer_test_report.py softcoops` | PASS | Customer report rendered. |

## Passed Checks

- APA-001 canonical case exists.
- AP Processor prompt exists.
- `run-config.yaml` scopes execution to:
  - module: `ap-automation`
  - scenario: `APA-001`
- Environment URL is configured and explicitly confirmed as UAT-equivalent:
  - `https://softcoops.softco.com:8443/softco/`
- `environment_type` is `uat`.
- AP Processor and Delivery Consultant mappings exist with external `wincred://`
  secret references.
- AP Non-PO org is configured: `AUTO`.
- Existing queue-scoped case is configured: `103099`.
- Vendor identifier is configured: `TEST-VENDOR-001`.
- `Demo101.pdf` exists:
  - `02-customers/softcoops/data/non_po_invoices/Demo101.pdf`
- Upload workspace path resolves inside:
  - `02-customers/softcoops/runtime/upload-workspace/LOCALTEST-CHECK/`
- Queue-scoped AP actions exist for:
  - open New Invoices
  - assert New Invoices context
  - open case from New Invoices
- Playwright is installed in `.venv-playwright`.

## Expected Blocks

These are correct safety blocks, not local test failures:

| Block | Reason |
| --- | --- |
| `allow_live_browser_run` | Currently `false`; live execution is deliberately disabled. |
| human confirmations | Preflight was run without live-run confirmations, so non-production, credential-local-only, and browser-run confirmations remain blocked. |
| live runner | `preflight_browser_run.py` is a fail-closed skeleton and does not launch a browser. |
| `create_non_po_invoice_from_scratch` | Still raises `LIVE_UI_DISCOVERY_REQUIRED`; selectors and field behavior have not been mapped in approved UAT. |
| upload-root restriction | Prior finding remains recorded; local path readiness passes, but browser runtime upload still needs controlled discovery. |
| New Invoices access | Prior access warning remains; local test cannot verify live user access. |

## Current Local Evidence

Upload dry-run resolved:

```text
source_path:
02-customers/softcoops/data/non_po_invoices/Demo101.pdf

allowed_workspace:
C:\Working\Automated SoftCo Unit Testing\Testing-Agents\02-customers\softcoops\runtime\upload-workspace\LOCALTEST-CHECK

staged_path:
C:\Working\Automated SoftCo Unit Testing\Testing-Agents\02-customers\softcoops\runtime\upload-workspace\LOCALTEST-CHECK\Demo101.pdf
```

Playwright verification:

```text
Version 1.60.0
```

Report outputs:

- `02-customers/softcoops/test-report.json`
- `02-customers/softcoops/customer-test-report.md`

## What This Local Test Proves

- The repo can run safe offline checks.
- The APA-001 scope is narrow and does not accidentally include APA-002 through
  APA-020.
- The invoice PDF exists and can be resolved into a safe upload workspace path.
- Playwright is installed locally.
- Reporting scripts are functional.

## What This Local Test Does Not Prove

- It does not prove credentials resolve.
- It does not prove login works.
- It does not prove `Auto AP User` can access `AP Tasks > New Invoices`.
- It does not prove Playwright can upload the PDF in the live browser runtime.
- It does not prove the Non-PO invoice can be created or coded.
- It does not prove UI selectors for header, row, coding, submit, or validation.

## Next Required Step

Before any browser run, perform a controlled live UI discovery session. The first
session should only prove:

1. Login works with local credential references.
2. `Auto AP User` can access `AP Tasks > New Invoices`.
3. The staged PDF path can be selected by Playwright.

Do not attempt full Non-PO coding until those three checks pass and
`create_non_po_invoice_from_scratch` is implemented from verified selectors.
