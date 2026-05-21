# PRE-BROWSER-RUN Readiness V2

## Status

Recommendation: **Ready for offline preflight only; still no-go for live browser automation**.

This pass improved offline safety controls. It did not make live execution safe,
and it did not launch a browser, log in, contact the target application, or
resolve credentials.

## What Was Fixed Offline

- Added `99-scripts/safe_compile.py` so compile checks can run with a temporary
  pycache prefix instead of writing into protected repo `__pycache__` folders.
- Added `requirements-browser.txt` with optional future browser-discovery
  dependencies and a warning that installing dependencies does not authorize a
  browser run.
- Added explicit environment guard fields to
  `02-customers/softcoops/customer-config.yaml`:
  - `environment_type: unconfirmed`
  - `allow_live_browser_run: false`
- Added `99-scripts/upload_workspace.py`, an offline upload helper that validates
  the active invoice PDF and resolves a staged path under
  `02-customers/softcoops/runtime/upload-workspace/{run_id}`.
- Added `02-customers/softcoops/runtime/.gitignore` so runtime uploads,
  screenshots, logs, and evidence are not committed.
- Added `99-scripts/preflight_browser_run.py`, a fail-closed preflight skeleton
  that checks customer, scenario, run scope, environment flags, confirmations,
  and upload workspace readiness.
- Updated `create_non_po_invoice_from_scratch` with an explicit action contract
  and a `LIVE_UI_DISCOVERY_REQUIRED` failure.
- Updated dry-run readiness logic so live UI discovery placeholders remain
  blockers.

## What Remains Blocked

| Blocker | Status | Owner Type |
| --- | --- | --- |
| Environment is not confirmed UAT/test/non-production | BLOCKED | environment/config |
| `allow_live_browser_run` is false | BLOCKED | environment/config |
| Safe live browser runner is skeleton only | BLOCKED | code |
| `create_non_po_invoice_from_scratch` requires live UI discovery | BLOCKED | code |
| Demo101 upload-root behavior is not proven in browser runtime | BLOCKED | environment/code |
| Playwright is not installed in the active Python environment | BLOCKED | environment |
| AP user access to `AP Tasks > New Invoices` is not re-verified | BLOCKED | access |

## Human Confirmation Still Required

- Confirm the target URL is non-production.
- Confirm local `wincred://...` references resolve without exposing secret
  values.
- Confirm no production credentials or production data will be used.
- Confirm AP user access to `AP Tasks > New Invoices`.
- Confirm cleanup or rollback expectations for test invoice/work item creation.

## Live UI Discovery Still Required

These items must remain marked `LIVE_UI_DISCOVERY_REQUIRED` until a controlled
browser discovery session is approved:

- Login/navigation selectors and safe credential injection.
- `AP Tasks > New Invoices` current UI behavior.
- New Non-PO invoice create path.
- PDF upload control and accepted upload root.
- Org selection/confirmation.
- Header fields and at least one row field.
- Submit/save behavior.
- Result/status capture.
- Delivery Consultant handoff proof.

## Safe Commands Verified Or Available

Verified safe commands:

```powershell
python 99-scripts/safe_compile.py
python 99-scripts/sync_test_report.py softcoops
python 99-scripts/render_customer_test_report.py softcoops
```

Safe upload dry-run command:

```powershell
python 99-scripts/upload_workspace.py --customer softcoops --scenario APA-001 --run-id DRYRUN-CHECK
```

Safe preflight-only command:

```powershell
python 99-scripts/preflight_browser_run.py --customer softcoops --scenario APA-001 --run-id DRYRUN-CHECK --confirm-non-production --confirm-credentials-local-only --confirm-browser-run
```

This command is expected to exit blocked until the environment is confirmed and
the live runner is implemented. It must not launch a browser.

## First Possible Browser Run

No safe live browser command exists yet.

The first future command should still be a preflight-only command. A live mode
must not be added until:

- environment metadata is confirmed and allowed,
- dependencies are installed in a project-local environment,
- upload staging is proven,
- AP user access is confirmed,
- live UI selectors are discovered in approved UAT,
- `create_non_po_invoice_from_scratch` is implemented from verified selectors,
- evidence/reporting writes are implemented,
- explicit run flags are required.

## Pod Alpha Metrics

Metrics are not faked. The preflight skeleton emits placeholders for:

- scenario
- run ID
- start time
- end time
- manual effort estimate
- agent execution time
- automation coverage percentage
- blocker count
- blocker category
- pass/fail/not-run status
- evidence path

Values remain `PENDING_FIRST_LIVE_RUN` or `PENDING_SME_ESTIMATE` until an
approved first live run is performed.
