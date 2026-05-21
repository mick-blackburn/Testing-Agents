# PAS-017 - Re-Approve Spend Plan from Re-Approve queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-approver
- Role Name: Approver

## Canonical Metadata
- Case ID: `PAS-017`
- Module: `pre-approved-spend`
- Scenario Status: `Executable`
- Legacy Ref: `17`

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
| PAS-017-S01 | Approver | `{username_for_role}` | Enter scenario through required queue/entry point for module `pre-approved-spend`. | Entry gate is valid and case context is loaded. |  |  | PAS-017 |
| PAS-017-S02 | Approver | `{username_for_role}` | Execute task `Re-Approve Spend Plan from Pre-Approved Spends to Re-Approve queue`. | Action is saved/applied with no blocking validation errors. |  |  | PAS-017 |
| PAS-017-S03 | Approver | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Edit an existing purchase plan and double plan amount. Check Original Budget Amount is set correctly. Log in as approver and approve price change` |  |  | PAS-017 |
| PAS-017-S04 | Approver | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | PAS-017 |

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



