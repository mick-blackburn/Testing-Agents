# SoftCoOps APA-001 Smoke Runbook

SoftCoOps customer files under `02-customers/softcoops` are runtime input/state.
Do not store credentials there; runtime users reference external secrets through
`agent-account-setup.yaml` values such as `wincred://...`.

## Scope

- Customer: `softcoops`
- First proof point: `APA-001 - New Non PO Invoice`
- Scope control: `02-customers/softcoops/run-config.yaml`
- Canonical case: `01-global-test-cases/01-canonical-test-cases/APA-001 - New Non PO Invoice.md`
- AP UI actions: `01-global-test-cases/02-ui-actions/ap/invoice-actions.py`
- Validation entry point: `01-global-test-cases/03-validation-engine/validator.py`

## Repository Checks

Run from the repository root:

```powershell
python -m compileall -q 99-scripts 01-global-test-cases/02-ui-actions 01-global-test-cases/03-validation-engine
python 99-scripts/dry_run_apa001.py softcoops --record
python 99-scripts/sync_test_report.py softcoops
python 99-scripts/render_customer_test_report.py softcoops
```

If local `__pycache__` files are locked or read-only, run the compile check with
a temporary cache prefix:

```powershell
$env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP 'testing-agents-codex-pycache'
python -m compileall -q 99-scripts 01-global-test-cases/02-ui-actions 01-global-test-cases/03-validation-engine
```

## APA-001 Runtime Smoke

Execution is prompt-driven, not script-driven.

1. Load global execution context from `00-readme.md`.
2. Load the AP Processor role from `00-global-agents/auto-ap-user.md`.
3. Load canonical case `APA-001 - New Non PO Invoice.md`.
4. Load SoftCoOps inputs: `customer-config.yaml`, `agent-account-setup.yaml`,
   `data/ap-non-po.yaml`, `data/non_po_invoices/manifest.yaml`,
   `schemas/workflow-schema.xml`, and `schemas/rule-actions.xml`.
5. Resolve the acting user secret externally from Windows Credential Manager.
6. Start in `AP Tasks > New Invoices`; fail the scenario if this queue is not
   visible to the acting AP user.
7. Use only global UI actions from `01-global-test-cases/02-ui-actions`.
8. Record every failure in `execution-state.json`, `findings/findings.yaml`, and
   `test-report.json`; then rerun the sync/render commands above.

When live browser execution is not available, use the dry-run harness:

```powershell
python 99-scripts/dry_run_apa001.py softcoops --record
python 99-scripts/sync_test_report.py softcoops
python 99-scripts/render_customer_test_report.py softcoops
```

The dry-run harness records a clean APA-001 result without resolving secrets,
logging in, uploading files, or using Search queues. It must not be treated as a
live PASS.

## Current APA-001 Blockers

- The create-from-scratch AP Non-PO UI action is still fail-closed in
  `invoice-actions.py`.
- File upload of `data/non_po_invoices/Demo101.pdf` has previously been blocked
  by the local Playwright file-root restriction.
- Handoff proof to the Delivery Consultant queue/state is not yet mapped as a
  reusable UI action.
