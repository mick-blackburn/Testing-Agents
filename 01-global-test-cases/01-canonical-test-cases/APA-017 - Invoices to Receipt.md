# APA-017 - Invoices to Receipt

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-receiver
- Role Name: Receiver

## Canonical Metadata
- Case ID: `APA-017`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `17`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Receiver`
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
| APA-017-S01 | Receiver | `{username_for_role}` | Enter scenario through required queue/entry point for module `ap-automation`. | Entry gate is valid and case context is loaded. |  |  | APA-017 |
| APA-017-S02 | Receiver | `{username_for_role}` | Execute task `Invoices to Receipt`. | Action is saved/applied with no blocking validation errors. |  |  | APA-017 |
| APA-017-S03 | Receiver | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Invoices related to unreceipted Purchase Orders are routed for receipting. Either to the known requisitioner or for manual matching. Once the receipt is processed in SoftCo or the ERP, the invoice is automatically sent for matching upon GRN upload in SoftCo.` |  |  | APA-017 |
| APA-017-S04 | Receiver | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-017 |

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



