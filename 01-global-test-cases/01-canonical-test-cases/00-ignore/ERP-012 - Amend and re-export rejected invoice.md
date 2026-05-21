# ERP-012 - Amend and re-export rejected invoice

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ap-user
- Role Name: AP Processor

## Canonical Metadata
- Case ID: `ERP-012`
- Module: `erp-invoice-integration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `12`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `AP Processor`
- Supporting roles: `Integration Admin`
- Expected first handoff target: `Integration Admin`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ERP-012-S01 | AP Processor | `{username_for_role}` | Enter scenario through required queue/entry point for module `erp-invoice-integration`. | Entry gate is valid and case context is loaded. |  |  | ERP-012 |
| ERP-012-S02 | AP Processor | `{username_for_role}` | Execute task `Amend and re-export rejected invoice`. | Action is saved/applied with no blocking validation errors. |  |  | ERP-012 |
| ERP-012-S03 | AP Processor | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Rejected invoices cases can be viewed in ERP Exception AP Tasks queue in AP Automation. Corrective action taken based on feedback provided by ERP system, save the record and route the invoice to Ready for Export. Test returns to ERP001 (repeat test cycle)` |  |  | ERP-012 |
| ERP-012-S04 | AP Processor | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ERP-012 |

## Pass / Fail Rules
- PASS: all steps complete in order and expected outcomes are met.
- FAIL: any step cannot be completed as written, or expected outcome is not met.
- On FAIL, stop scenario immediately and record:
  - `failed_step`
  - `failure_reason`
  - `required_action`
  - `evidence_ref`

## Evidence Required
- Before and after owner/queue state.
- Tracking value and live case/transaction ID.
- Validation result and handoff expected vs actual.



