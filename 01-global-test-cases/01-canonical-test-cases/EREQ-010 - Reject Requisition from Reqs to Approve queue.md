# EREQ-010 - Reject Requisition from Reqs to Approve queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-approver
- Role Name: Approver

## Canonical Metadata
- Case ID: `EREQ-010`
- Module: `ereq`
- Scenario Status: `Executable`
- Legacy Ref: `10`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Approver`
- Supporting roles: `Requisitioner`
- Expected first handoff target: `Requisitioner`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EREQ-010-S01 | Approver | `{username_for_role}` | Enter scenario through required queue/entry point for module `ereq`. | Entry gate is valid and case context is loaded. |  |  | EREQ-010 |
| EREQ-010-S02 | Approver | `{username_for_role}` | Execute task `Reject Requisition for approval from Reqs to Approve queue`. | Action is saved/applied with no blocking validation errors. |  |  | EREQ-010 |
| EREQ-010-S03 | Approver | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Log on a approver and reject Requisition from Reqs to Approve queue. Purchase Order not created and request sent back to requisition in Rejected Reqs queue` |  |  | EREQ-010 |
| EREQ-010-S04 | Approver | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | EREQ-010 |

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



