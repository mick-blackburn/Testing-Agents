# BES-009 - Bespoke Placeholder 009

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Delivery Consultant

## Canonical Metadata
- Case ID: `BES-009`
- Module: `other-bespoke-tests`
- Scenario Status: `Non-active (scaffold)`
- Legacy Ref: `BES009`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Delivery Consultant`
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
| BES-009-S01 | Delivery Consultant | `{username_for_role}` | Enter scenario through required queue/entry point for module `other-bespoke-tests`. | Entry gate is valid and case context is loaded. |  |  | BES-009 |
| BES-009-S02 | Delivery Consultant | `{username_for_role}` | Execute task ``. | Action is saved/applied with no blocking validation errors. |  |  | BES-009 |
| BES-009-S03 | Delivery Consultant | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `` |  |  | BES-009 |
| BES-009-S04 | Delivery Consultant | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | BES-009 |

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



