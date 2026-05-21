# APA-003 - Verify Non PO Invoice from Invoices to Verify queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-verifier
- Role Name: Verifier

## Canonical Metadata
- Case ID: `APA-003`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `3`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Verifier`
- Supporting roles: `Approver`
- Expected first handoff target: `Approver`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APA-003-S01 | Verifier | `{username_for_role}` | Enter scenario through required queue/entry point for module `ap-automation`. | Entry gate is valid and case context is loaded. |  |  | APA-003 |
| APA-003-S02 | Verifier | `{username_for_role}` | Execute task `Verify Non PO Invoice from Invoices to Verify queue`. | Action is saved/applied with no blocking validation errors. |  |  | APA-003 |
| APA-003-S03 | Verifier | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `When submitting a Non PO invoice for approval, a verifier and then an approver are selected. The invoice is routed to the **Invoices to Verify** queue, where it remains until the verifier takes action. Upon verification, it automatically advances to the approver for further processing.` |  |  | APA-003 |
| APA-003-S04 | Verifier | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-003 |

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



