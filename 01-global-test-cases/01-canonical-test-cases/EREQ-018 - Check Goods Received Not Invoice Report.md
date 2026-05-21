# EREQ-018 - Check Goods Received Not Invoice Report

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Support Monitor

## Canonical Metadata
- Case ID: `EREQ-018`
- Module: `ereq`
- Scenario Status: `Executable`
- Legacy Ref: `18`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Support Monitor`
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
| EREQ-018-S01 | Support Monitor | `{username_for_role}` | Enter scenario through required queue/entry point for module `ereq`. | Entry gate is valid and case context is loaded. |  |  | EREQ-018 |
| EREQ-018-S02 | Support Monitor | `{username_for_role}` | Execute task `Check Goods Received Not Invoice Report`. | Action is saved/applied with no blocking validation errors. |  |  | EREQ-018 |
| EREQ-018-S03 | Support Monitor | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Report runs with accurate data` |  |  | EREQ-018 |
| EREQ-018-S04 | Support Monitor | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | EREQ-018 |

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



