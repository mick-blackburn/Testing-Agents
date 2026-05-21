# ADMIN-013 - Offline Approval response

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ADMIN-013`
- Module: `administration`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `13`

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
| ADMIN-013-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `administration`. | Entry gate is valid and case context is loaded. |  |  | ADMIN-013 |
| ADMIN-013-S02 | Integration Admin | `{username_for_role}` | Execute task `Offline Approval / response`. | Action is saved/applied with no blocking validation errors. |  |  | ADMIN-013 |
| ADMIN-013-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Running **409_importEmailResponse** processes offline approvals as expected: the job completes without errors, emails are moved to the **PROCESSED** folder, SoftCo cases transition to the correct activity, and **REJECT** comments are applied or the action is rejected if mandatory comments are missing.` |  |  | ADMIN-013 |
| ADMIN-013-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ADMIN-013 |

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



