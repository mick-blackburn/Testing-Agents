# EREQ-007 - Raise Requisition from Draft Reqs queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ereq-user
- Role Name: Requisitioner

## Canonical Metadata
- Case ID: `EREQ-007`
- Module: `ereq`
- Scenario Status: `Executable`
- Legacy Ref: `7`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Requisitioner`
- Supporting roles: `Verifier, Approver`
- Expected first handoff target: `Verifier`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EREQ-007-S01 | Requisitioner | `{username_for_role}` | Enter scenario through required queue/entry point for module `ereq`. | Entry gate is valid and case context is loaded. |  |  | EREQ-007 |
| EREQ-007-S02 | Requisitioner | `{username_for_role}` | Execute task `Raise Requsition from Draft Reqs queue`. | Action is saved/applied with no blocking validation errors. |  |  | EREQ-007 |
| EREQ-007-S03 | Requisitioner | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Go to Draft Reqs and complete a draft requisition. Draft to be accurate based on what was saved to draft` |  |  | EREQ-007 |
| EREQ-007-S04 | Requisitioner | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | EREQ-007 |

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



