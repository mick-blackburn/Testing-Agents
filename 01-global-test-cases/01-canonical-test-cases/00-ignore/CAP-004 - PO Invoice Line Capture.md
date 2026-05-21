# CAP-004 - PO Invoice Line Capture

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Capture Analyst

## Canonical Metadata
- Case ID: `CAP-004`
- Module: `capture`
- Scenario Status: `Executable`
- Legacy Ref: `4`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Capture Analyst`
- Supporting roles: `Delivery Consultant`
- Expected first handoff target: `Delivery Consultant`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CAP-004-S01 | Capture Analyst | `{username_for_role}` | Enter scenario through required queue/entry point for module `capture`. | Entry gate is valid and case context is loaded. |  |  | CAP-004 |
| CAP-004-S02 | Capture Analyst | `{username_for_role}` | Execute task `PO Invoice Line Capture`. | Action is saved/applied with no blocking validation errors. |  |  | CAP-004 |
| CAP-004-S03 | Capture Analyst | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `The following line fields are captured correctly:-
 - Order Number (Leave Blank if not Multi PO Invoice)
 - Product Code
 - Unit of Measure
 - Quantity
 - Unit Price
 - Line Value` |  |  | CAP-004 |
| CAP-004-S04 | Capture Analyst | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | CAP-004 |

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



