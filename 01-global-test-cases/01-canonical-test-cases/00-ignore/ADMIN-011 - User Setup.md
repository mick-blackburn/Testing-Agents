# ADMIN-011 - User Setup

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ADMIN-011`
- Module: `administration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `11`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Integration Admin`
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
| ADMIN-011-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `administration`. | Entry gate is valid and case context is loaded. |  |  | ADMIN-011 |
| ADMIN-011-S02 | Integration Admin | `{username_for_role}` | Execute task `User Setup`. | Action is saved/applied with no blocking validation errors. |  |  | ADMIN-011 |
| ADMIN-011-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Create/Copy a user. 2x Email notifications to confirm setup and password reset sent. User able to log in and access defined by the Access Keys` |  |  | ADMIN-011 |
| ADMIN-011-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ADMIN-011 |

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



