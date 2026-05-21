# ERP-013 - ERP Outputs Payment Feedback

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ERP-013`
- Module: `erp-invoice-integration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `13`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Integration Admin`
- Supporting roles: `Support Monitor`
- Expected first handoff target: `Support Monitor`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ERP-013-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `erp-invoice-integration`. | Entry gate is valid and case context is loaded. |  |  | ERP-013 |
| ERP-013-S02 | Integration Admin | `{username_for_role}` | Execute task `ERP Outputs Payment Feedback`. | Action is saved/applied with no blocking validation errors. |  |  | ERP-013 |
| ERP-013-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Run a test payment run in ERP system to pay invoice processed from SoftCo. The ERP system is able to generate a Payment Feedback file containing the Case ID, voucher number, payment number and payment date as per the agreed file format.` |  |  | ERP-013 |
| ERP-013-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ERP-013 |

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



