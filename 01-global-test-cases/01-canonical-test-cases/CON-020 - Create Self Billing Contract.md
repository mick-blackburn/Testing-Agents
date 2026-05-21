# CON-020 - Create Self Billing Contract

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-contract-user
- Role Name: Contract Manager

## Canonical Metadata
- Case ID: `CON-020`
- Module: `contract-management`
- Scenario Status: `Executable`
- Legacy Ref: `20`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Contract Manager`
- Supporting roles: `Integration Admin`
- Expected first handoff target: `Integration Admin`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CON-020-S01 | Contract Manager | `{username_for_role}` | Enter scenario through required queue/entry point for module `contract-management`. | Entry gate is valid and case context is loaded. |  |  | CON-020 |
| CON-020-S02 | Contract Manager | `{username_for_role}` | Execute task `Create Self Billing Contract`. | Action is saved/applied with no blocking validation errors. |  |  | CON-020 |
| CON-020-S03 | Contract Manager | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Create a self billing invoice, that generates an invoice automatically per self billing schedule` |  |  | CON-020 |
| CON-020-S04 | Contract Manager | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | CON-020 |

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



