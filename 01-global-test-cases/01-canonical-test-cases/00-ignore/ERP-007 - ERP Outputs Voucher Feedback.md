# ERP-007 - ERP Outputs Voucher Feedback

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ERP-007`
- Module: `erp-invoice-integration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `7`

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
| ERP-007-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `erp-invoice-integration`. | Entry gate is valid and case context is loaded. |  |  | ERP-007 |
| ERP-007-S02 | Integration Admin | `{username_for_role}` | Execute task `ERP Outputs Voucher Feedback`. | Action is saved/applied with no blocking validation errors. |  |  | ERP-007 |
| ERP-007-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `ERP able to successfully post the invoice export file provided by SoftCo with no manipulation. Invoice data successfully and accuretly uploaded into ERP system and expecting GL postings are correct. An internal ERP voucher number is assigned and the SoftCo Case ID is stored against the record. The ERP system is able to generate a Voucher Feedback file containing the Case ID, voucher number and voucher date as per the agreed file format` |  |  | ERP-007 |
| ERP-007-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ERP-007 |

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



