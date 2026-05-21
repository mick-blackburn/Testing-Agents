# No-Go Remediation Plan

Target: `softcoops` / `ap-automation` / `APA-001 - New Non PO Invoice`

## No-Go Summary

The previous readiness check is a correct no-go. Offline remediation can improve
guardrails, dependency documentation, compile checks, upload staging, and
preflight structure. It cannot prove live access, discover selectors, resolve
upload-runtime restrictions, or authorize the environment.

## Blocker Classification

- Can be fixed offline now:
  - Repo compile/cache check writes to protected `__pycache__` folders.
  - Missing explicit environment guard fields.
  - Missing upload-staging convention.
  - Missing dependency setup documentation.
  - Missing fail-closed browser preflight skeleton.
  - Missing explicit action contract for AP Non-PO create-from-scratch.
- Requires human confirmation:
  - Target environment is UAT/test/non-production.
  - Credentials resolve locally from `wincred://...` without exposing values.
  - AP user is entitled to `AP Tasks > New Invoices`.
  - Rollback/cleanup approach is acceptable.
- Requires live browser/UI discovery:
  - Login/navigation selectors.
  - AP Tasks/New Invoices UI behavior.
  - Non-PO invoice create path.
  - PDF upload control and browser upload root behavior.
  - Header/row field selectors and validation messages.
  - Submit/status/handoff proof capture.
- Should remain fail-closed for safety:
  - `create_non_po_invoice_from_scratch`.
  - Any live browser runner.
  - Any environment that is not explicitly classified and allowed.

## Remediation Items

| Blocker | Category | Recommended Fix | Risk | Owner Type | Must Fix Before First Browser Run | Acceptance Criteria |
| --- | --- | --- | --- | --- | --- | --- |
| Default compile command writes bytecode into protected repo folders | Can be fixed offline now | Use `99-scripts/safe_compile.py`, which uses a temporary pycache prefix | Low | code | Yes | `python 99-scripts/safe_compile.py` passes without writing repo `__pycache__` |
| Missing dependency readiness | Can be fixed offline now | Document optional browser dependencies in `requirements-browser.txt` | Low | code/config | Yes | Dependencies are listed and docs state install does not authorize browser run |
| Environment not proven UAT/test | Requires human confirmation | Set `environment_type` to an allowed non-production value only after confirmation; keep `allow_live_browser_run: false` until approved | High | environment/config | Yes | Preflight passes env type, URL, and explicit allow flag |
| No hard environment gate | Can be fixed offline now | Add fail-closed preflight skeleton that checks env type, URL heuristic, allow flag, and human confirmations | Medium | code | Yes | `preflight_browser_run.py` blocks current config and lists checks |
| Run could accidentally broaden scope later | Can be fixed offline now | Guard browser preflight to require customer `softcoops`, scenario `APA-001`, and run-config scenario list exactly `[APA-001]` | Medium | code/config | Yes | Preflight `would_run` lists only `APA-001` when other gates pass |
| No safe live browser runner | Can be fixed offline now partially | Add preflight-only skeleton; leave live launch blocked until implementation and approvals | High | code | Yes | Script defaults to preflight, never launches browser, and exits blocked |
| `create_non_po_invoice_from_scratch` fail-closed | Requires live browser/UI discovery | Keep fail-closed; add action contract and discovery guide | High | code | Yes | Action raises `LIVE_UI_DISCOVERY_REQUIRED` until mapped in approved UAT |
| Upload-root restriction | Can be fixed offline now partially | Add upload workspace helper that validates repo-relative source and stages into `runtime/upload-workspace/{run_id}` | Medium | code/data | Yes | Dry-run proves resolved staged path stays inside allowed workspace |
| Browser upload root still unknown | Requires live browser/UI discovery | During approved discovery, confirm Playwright can upload from staged absolute path | High | environment/code | Yes | A controlled discovery run proves file chooser/set-input-files can read staged file |
| AP user queue access unknown | Requires human confirmation/live discovery | Human confirms entitlement before run; controlled discovery verifies visibility | High | access | Yes | Evidence shows AP user can access `AP Tasks > New Invoices` |
| Evidence/reporting missing for live run | Can be fixed offline now partially | Define evidence path and metrics placeholders in preflight output | Medium | code | Should fix | First live runner writes screenshot/log refs and metrics |
| Legacy script layout drift | Can be fixed offline later | Update or retire old workbook/canonical builder scripts | Medium | code | No | Scripts either pass or are marked legacy with current paths |
| XML validation adapter missing | Requires code work/live data validation design | Build adapter from exported XML to validator rule dicts | Medium | code | Should fix | APA-001 post-entry validation uses deterministic rules |

## Acceptance Before First Browser Run

- `python 99-scripts/safe_compile.py` passes.
- `python 99-scripts/upload_workspace.py --customer softcoops --scenario APA-001 --run-id DRYRUN-CHECK` passes in dry-run mode.
- `python 99-scripts/preflight_browser_run.py --customer softcoops --scenario APA-001 --run-id DRYRUN-CHECK --confirm-non-production --confirm-credentials-local-only --confirm-browser-run` remains blocked until environment and live runner are explicitly safe.
- `02-customers/softcoops/customer-config.yaml` has confirmed non-production environment metadata and an explicit allow flag only after human approval.
- `create_non_po_invoice_from_scratch` is mapped against approved UAT UI or remains fail-closed.
- Human confirms credentials locally and access to `AP Tasks > New Invoices` without exposing credential values.
