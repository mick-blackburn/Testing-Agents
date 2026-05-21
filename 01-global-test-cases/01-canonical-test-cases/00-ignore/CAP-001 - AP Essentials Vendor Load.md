# CAP-001 - AP Essentials Vendor Load

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `CAP-001`
- Module: `capture`
- Scenario Status: `Executable`
- Legacy Ref: `1`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Integration Admin`
- Supporting roles: `Capture Analyst`
- Expected first handoff target: `Capture Analyst`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CAP-001-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `capture`. | Entry gate is valid and case context is loaded. |  |  | CAP-001 |
| CAP-001-S02 | Integration Admin | `{username_for_role}` | Execute task `AP Essentials Vendor Load`. | Action is saved/applied with no blocking validation errors. |  |  | CAP-001 |
| CAP-001-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Vendors in SoftCo are exported in the correct format to AP Essentials via the 521 IS Job.` |  |  | CAP-001 |
| CAP-001-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | CAP-001 |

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



