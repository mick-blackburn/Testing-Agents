# ADMIN-014 - Surcharges

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ADMIN-014`
- Module: `administration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `14`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Integration Admin`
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
| ADMIN-014-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `administration`. | Entry gate is valid and case context is loaded. |  |  | ADMIN-014 |
| ADMIN-014-S02 | Integration Admin | `{username_for_role}` | Execute task `Surcharges`. | Action is saved/applied with no blocking validation errors. |  |  | ADMIN-014 |
| ADMIN-014-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Ensure that the necessary surcharges (e.g., Freight), as specified by CSD, are correctly created in SoftCo. Confirm that adding surcharges is supported and functional within AP Automation.` |  |  | ADMIN-014 |
| ADMIN-014-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ADMIN-014 |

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



