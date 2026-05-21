# ORD-007 - Receipt Purchase Order in GRN queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-receiver
- Role Name: Receiver

## Canonical Metadata
- Case ID: `ORD-007`
- Module: `orders`
- Scenario Status: `Executable`
- Legacy Ref: `7`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Receiver`
- Supporting roles: `AP Processor`
- Expected first handoff target: `AP Processor`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ORD-007-S01 | Receiver | `{username_for_role}` | Enter scenario through required queue/entry point for module `orders`. | Entry gate is valid and case context is loaded. |  |  | ORD-007 |
| ORD-007-S02 | Receiver | `{username_for_role}` | Execute task `Receipt Purchase Order in GRN queue`. | Action is saved/applied with no blocking validation errors. |  |  | ORD-007 |
| ORD-007-S03 | Receiver | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Process PO invoice with GRN row level match product lines. Invoice sent to requisitioner to GRN…. Receipt in ERP system, GRN comes in, updates order and matches to invoice. If receipt in SoftCo, user receipts with order in Orders and AP Automation` |  |  | ORD-007 |
| ORD-007-S04 | Receiver | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ORD-007 |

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



