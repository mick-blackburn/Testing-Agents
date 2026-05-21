# CAP-010 - Duplicate Invoices

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Capture Analyst

## Canonical Metadata
- Case ID: `CAP-010`
- Module: `capture`
- Scenario Status: `Executable`
- Legacy Ref: `10`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Capture Analyst`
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
| CAP-010-S01 | Capture Analyst | `{username_for_role}` | Enter scenario through required queue/entry point for module `capture`. | Entry gate is valid and case context is loaded. |  |  | CAP-010 |
| CAP-010-S02 | Capture Analyst | `{username_for_role}` | Execute task `Duplicate Invoices`. | Action is saved/applied with no blocking validation errors. |  |  | CAP-010 |
| CAP-010-S03 | Capture Analyst | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Invoice transfers to SoftCo via API. SWA is triggered and invoice moved to **Exceptions** queue` |  |  | CAP-010 |
| CAP-010-S04 | Capture Analyst | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | CAP-010 |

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



