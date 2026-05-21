# PRE-BROWSER-RUN Readiness

## A. Executive Summary

Recommendation: **Not ready for live browser automation**.

The repository can perform static checks, dry-run APA-001 readiness checks, sync
`test-report.json`, and render `customer-test-report.md`. It is not ready for a
safe live browser run because the configured URL does not clearly identify a
UAT/test environment, AP Non-PO create-from-scratch is still fail-closed, and a
previous upload-root restriction remains recorded for `Demo101.pdf`.

No browser was launched, no login was attempted, no target application call was
made, and no credential values were resolved or exposed during this check.

## B. Current Target

- Customer: `softcoops`
- Module: `ap-automation`
- Scenario: `APA-001 - New Non PO Invoice`
- Environment classification: **not proven safe**. Configured URL is
  `https://softcoops.softco.com:8443/softco/`, which does not contain `-uat` or
  `-test` and therefore fails the canonical APA-001 precondition.
- User roles involved:
  - Primary: `AP Processor`
  - Supporting/first handoff target: `Delivery Consultant`
- Run scope:
  - `02-customers/softcoops/run-config.yaml` scopes modules to `ap-automation`
  - `02-customers/softcoops/run-config.yaml` scopes scenarios to `APA-001`

## Execution Flow

Likely execution model:

```text
Human/operator
  -> prompt/orchestrator context from 00-readme.md and global agent prompts
  -> run-config.yaml selects customer/module/scenario
  -> canonical case APA-001 defines steps and pass/fail rules
  -> auto-ap-user prompt enforces AP Non-PO queue discipline
  -> customer-config.yaml supplies environment and org
  -> agent-account-setup.yaml supplies username plus external secret_ref only
  -> data/ap-non-po.yaml and manifest.yaml supply case/test document inputs
  -> UI actions under 01-global-test-cases/02-ui-actions drive browser actions
  -> validator.py validates runtime data after entry
  -> execution-state.json and findings.yaml record evidence/failures
  -> test-report.json stores cumulative scenario outcome
  -> render_customer_test_report.py writes customer-test-report.md
```

Likely runnable entry points today:

- Safe preflight/dry run: `python 99-scripts/dry_run_apa001.py softcoops`
- Report sync: `python 99-scripts/sync_test_report.py softcoops`
- Report render: `python 99-scripts/render_customer_test_report.py softcoops`

No safe live browser-run command exists in the repo yet. The UI action modules
look Playwright-shaped, but there is no complete runner that handles browser
startup, login, preflight guardrails, evidence capture, execution, and reporting.

## C. What Works Now

- Canonical APA-001 file exists at
  `01-global-test-cases/01-canonical-test-cases/APA-001 - New Non PO Invoice.md`.
- APA-001 now explicitly requires `AP Tasks > New Invoices` and forbids Search
  queues/detail-search tabs for AP Non-PO creation.
- AP Processor prompt enforces the same `AP Tasks > New Invoices` discipline.
- `run-config.yaml` scopes execution to `ap-automation` and `APA-001`.
- Required SoftCoOps customer files exist:
  - `customer-config.yaml`
  - `run-config.yaml`
  - `agent-account-setup.yaml`
  - `data/ap-non-po.yaml`
  - `data/non_po_invoices/manifest.yaml`
  - `schemas/workflow-schema.xml`
  - `schemas/rule-actions.xml`
  - `execution-state.json`
  - `findings/findings.yaml`
  - `test-report.json`
- `Demo101.pdf` exists at
  `02-customers/softcoops/data/non_po_invoices/Demo101.pdf`.
- Credential references are external: detected `secret_ref` entries use
  `wincred://`.
- No plaintext password/token/api-key style values were found by the preflight
  scan.
- `sync_test_report.py softcoops` passes and seeds one in-scope scenario.
- `render_customer_test_report.py softcoops` passes.
- Static Python syntax check passes when bytecode is redirected to a temp cache:

```powershell
$env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP 'testing-agents-codex-pycache'
python -m compileall -q 99-scripts 01-global-test-cases/02-ui-actions 01-global-test-cases/03-validation-engine
```

## D. What Is Blocked

| Blocker | Severity | Owner Type | Detail |
| --- | --- | --- | --- |
| Environment is not proven UAT/test | Critical | environment/config | APA-001 requires the environment URL to contain `-uat` or `-test`; the configured URL does not. |
| No safe live browser runner | Critical | code | Repo has Playwright-style actions but no complete live runner with login, hard preflight, evidence capture, and report update. |
| `create_non_po_invoice_from_scratch` is fail-closed | Critical | code | AP action raises `missing_ui_action`; header, row, upload, and submit flow are not mapped. |
| Existing upload-root restriction | High | environment/code | Finding records prior failure uploading `Demo101.pdf` because Playwright file access was restricted to `C:\Windows\System32`. |
| AP Tasks > New Invoices access not currently verified | High | access | Prior finding says the queue was not visible to the AP user at least once; dry-run cannot verify live access. |
| Browser dependencies missing | High | code/environment | `playwright` and `selenium` are not installed in the current Python environment. |
| Script dependency gaps | Medium | environment | `yaml` and `openpyxl` are not installed. Active sync avoids PyYAML, but workbook/build scripts still require these dependencies. |
| Layout drift in legacy build scripts | Medium | code | Some scripts still point to old paths such as `01-standard-system/08-scenarios/scenarios.yaml` and root workbook locations. |
| Validation adapter incomplete | Medium | code | `validator.py` validates dict rules, but no adapter maps exported XML schemas/rule-actions into that shape for APA-001. |
| Evidence capture not implemented | Medium | code | No standard screenshot/log output folder or browser evidence manifest exists. |

## E. Browser-Run Risks

- Authentication risks:
  - Credentials are external, which is good, but no live runner exists to
    retrieve them safely without printing them.
  - Human preflight must confirm local credential references resolve without
    exposing values.
- Wrong-environment risks:
  - Current URL does not clearly identify UAT/test.
  - A hard preflight must block any URL that does not match an allowlist or a
    clear test/UAT pattern.
- Data creation risks:
  - APA-001 creates or completes an invoice-like work item.
  - Existing case mode uses `existing_case_id: "103099"`, which may mutate a
    shared work item if reused.
- Upload risks:
  - `Demo101.pdf` path is repo-relative and exists, but prior live evidence says
    the browser runtime could not access it because of upload-root restrictions.
  - Browser upload should use a resolved absolute path inside an explicitly
    allowed workspace/upload root.
- Selector/UI fragility risks:
  - Existing AP selectors are mostly text-based (`AP Tasks`, `New Invoices`,
    case text) and may be fragile.
  - No login selectors, org selectors, upload selectors, field-entry selectors,
    status capture, or handoff selectors are mapped for APA-001.
- Reporting risks:
  - Dry-run/report scripts work, but a live browser runner does not yet have a
    guaranteed write path to `execution-state.json`, `findings.yaml`, and
    `test-report.json`.

## F. Required Fixes Before Browser Run

Must-fix:

- Replace or prove the configured URL is a UAT/test/non-production target.
- Add a hard environment preflight that blocks execution unless the URL is in an
  approved test/UAT allowlist.
- Implement or explicitly defer a safe live browser runner. It must perform
  preflight checks before login and must not print secrets.
- Implement APA-001 AP actions for:
  - `AP Tasks > New Invoices` access confirmation
  - New/Invoice Advanced or approved create path
  - PDF upload using an allowed absolute file path
  - org selection/confirmation
  - header field entry
  - at least one invoice row entry
  - submit/save action
  - status/result capture
- Resolve the upload-root restriction and document the allowed upload root.
- Verify AP user access to `AP Tasks > New Invoices`.
- Install and pin the chosen browser framework dependencies.

Should-fix:

- Add an evidence output convention, for example
  `02-customers/softcoops/evidence/{run_id}/`, before the browser run.
- Add a schema/rule adapter that converts exported XML into validator rules.
- Add a live-run report writer that updates `execution-state.json`,
  `findings.yaml`, `test-report.json`, and then renders
  `customer-test-report.md`.
- Update or retire legacy path-drift scripts:
  - `build_process_suite_from_workbook.py`
  - `build_canonical_markdown_cases.py`
  - `promote_findings.py`

Nice-to-have:

- Add stable data-testid-style selector support if available in the application.
- Add a preflight command that reports dependency/install status without
  attempting login.
- Add an artifact manifest linking screenshots, logs, run ID, and report entry.

## G. Safe Browser-Run Checklist

A human must complete this immediately before any browser launch:

- [ ] Confirm VPN/network access.
- [ ] Confirm target is UAT/test and explicitly approved for automation.
- [ ] Confirm no production credentials or production data are used.
- [ ] Confirm credential references resolve locally without exposing values.
- [ ] Confirm AP user can access `AP Tasks > New Invoices`.
- [ ] Confirm invoice PDF path is inside the allowed upload workspace.
- [ ] Confirm `run-config.yaml` is scoped to `APA-001` only.
- [ ] Confirm screenshots/log output folder exists.
- [ ] Confirm test record naming convention includes run ID/date.
- [ ] Confirm rollback/cleanup approach is known.
- [ ] Confirm `create_non_po_invoice_from_scratch` no longer fails closed.
- [ ] Confirm live runner will update report/finding/state artifacts.
- [ ] Confirm no Search queue or detail-search path will be used for AP Non-PO
  creation.

## H. Recommended First Browser Command

No safe browser command exists yet.

The safest command before any browser work remains the non-browser preflight:

```powershell
python 99-scripts/dry_run_apa001.py softcoops
```

Do not run a live browser command until the must-fix items above are complete.
When a live runner exists, its first mode should be a hard preflight-only mode,
for example:

```powershell
python 99-scripts/run_apa001_browser.py softcoops --preflight-only
```

That command does not exist today and should not be invented at run time.

## I. Pod Alpha Metric Baseline

Measure these on the first approved live run:

- Manual effort avoided:
  - Baseline estimate: capture current manual APA-001 execution estimate before
    running. Use 20-30 minutes as an initial placeholder only if no SME estimate
    exists.
- Agent execution time:
  - Capture start time, end time, and total elapsed seconds.
- Setup time:
  - Track dependency/setup time separately from scenario execution time.
- Blocker count:
  - Count by category: environment, access, upload, selector, data, validation,
    reporting.
- Pass/fail result:
  - Record final scenario status and failed step if failed.
- Automation coverage percentage for APA-001:
  - Current pre-browser estimate: about 25%.
  - Automated or scaffolded: queue open/context guard, existing-case open,
    generic submit, static dry-run/reporting.
  - Missing/blocking: login, org selection, create-from-scratch, upload, field
    entry, result validation, handoff proof, screenshots/log capture.

Minimum evidence for the metrics story:

- Start time and end time.
- Scenario status.
- Manual time estimate.
- Agent time taken.
- Setup time.
- Blocker category.
- Screenshot/log references.
- Live case/invoice ID and tracking value.
- Defect/finding summary if failed.

## Command Results Captured

- `python -m compileall -q 99-scripts 01-global-test-cases/02-ui-actions 01-global-test-cases/03-validation-engine`
  failed because existing `__pycache__` writes are denied.
- Compile with `PYTHONPYCACHEPREFIX` redirected to temp passed.
- `python 99-scripts/sync_test_report.py softcoops` passed.
- `python 99-scripts/render_customer_test_report.py softcoops` passed.
- `python 99-scripts/dry_run_apa001.py softcoops` did not modify reports and
  returned blocked readiness:
  - environment URL does not contain `-uat` or `-test`
  - `create_non_po_invoice_from_scratch` remains fail-closed
  - upload-root restriction remains recorded
  - prior New Invoices access finding remains a warning
