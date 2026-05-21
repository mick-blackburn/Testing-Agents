# PAS-015 - Send an Approved Pre Approved Spend Plan for editing

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ereq-user
- Role Name: Requisitioner

## Canonical Metadata
- Case ID: `PAS-015`
- Module: `pre-approved-spend`
- Scenario Status: `Executable`
- Legacy Ref: `15`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Requisitioner`
- Supporting roles: `Approver`
- Expected first handoff target: `Approver`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PAS-015-S01 | Requisitioner | `{username_for_role}` | Enter scenario through required queue/entry point for module `pre-approved-spend`. | Entry gate is valid and case context is loaded. |  |  | PAS-015 |
| PAS-015-S02 | Requisitioner | `{username_for_role}` | Execute task `Send an Approved Pre Approved Spend Plan for editing`. | Action is saved/applied with no blocking validation errors. |  |  | PAS-015 |
| PAS-015-S03 | Requisitioner | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Find an approved Pre Approved Spend plan in Approved Virtual Folder. Open the plan and send for Editing (or Re-Approval). The plan should moved to no longer be available for approved plan users and the` |  |  | PAS-015 |
| PAS-015-S04 | Requisitioner | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | PAS-015 |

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



