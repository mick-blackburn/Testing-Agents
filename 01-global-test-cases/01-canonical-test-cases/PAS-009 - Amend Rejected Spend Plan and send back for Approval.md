# PAS-009 - Amend Rejected Spend Plan and send back for Approval

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ereq-user
- Role Name: Requisitioner

## Canonical Metadata
- Case ID: `PAS-009`
- Module: `pre-approved-spend`
- Scenario Status: `Executable`
- Legacy Ref: `9`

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
| PAS-009-S01 | Requisitioner | `{username_for_role}` | Enter scenario through required queue/entry point for module `pre-approved-spend`. | Entry gate is valid and case context is loaded. |  |  | PAS-009 |
| PAS-009-S02 | Requisitioner | `{username_for_role}` | Execute task `Amend Rejected Spend Plan and send back for Approval`. | Action is saved/applied with no blocking validation errors. |  |  | PAS-009 |
| PAS-009-S03 | Requisitioner | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Log in as Plan creater and go to Rejected queue in My Pre Approved Spend Plans. Rejected Spend plans can be viewed and edited. Make required changes to Spend Plan, save and resend for approval` |  |  | PAS-009 |
| PAS-009-S04 | Requisitioner | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | PAS-009 |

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



