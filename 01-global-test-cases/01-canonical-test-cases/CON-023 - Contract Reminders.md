# CON-023 - Contract Reminders

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Support Monitor

## Canonical Metadata
- Case ID: `CON-023`
- Module: `contract-management`
- Scenario Status: `Executable`
- Legacy Ref: `23`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Support Monitor`
- Supporting roles: `Contract Manager`
- Expected first handoff target: `Contract Manager`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CON-023-S01 | Support Monitor | `{username_for_role}` | Enter scenario through required queue/entry point for module `contract-management`. | Entry gate is valid and case context is loaded. |  |  | CON-023 |
| CON-023-S02 | Support Monitor | `{username_for_role}` | Execute task `Contract Reminders`. | Action is saved/applied with no blocking validation errors. |  |  | CON-023 |
| CON-023-S03 | Support Monitor | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Reminders generated based on single reminder or reminder countdown` |  |  | CON-023 |
| CON-023-S04 | Support Monitor | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | CON-023 |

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



