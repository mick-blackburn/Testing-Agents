# APA-009 - Reject Non PO Invoice from Email Request

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-approver
- Role Name: Approver

## Canonical Metadata
- Case ID: `APA-009`
- Module: `ap-automation`
- Scenario Status: `Non-active (scaffold-future-scope)`
- Legacy Ref: `9`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Approver`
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
| APA-009-S01 | Approver | `{username_for_role}` | Enter scenario through required queue/entry point for module `ap-automation`. | Entry gate is valid and case context is loaded. |  |  | APA-009 |
| APA-009-S02 | Approver | `{username_for_role}` | Execute task `Reject Non PO Invoice from Email Request (Offline Approval)`. | Action is saved/applied with no blocking validation errors. |  |  | APA-009 |
| APA-009-S03 | Approver | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `An email is sent to the user’s address from the designated no-reply email. Action buttons within the email generate a response directed to the correct reply address. Upon adding a comment and running IS Job **409_importEmailResponse**, the invoice is automatically moved to the **Rejected Invoices**` |  |  | APA-009 |
| APA-009-S04 | Approver | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-009 |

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



