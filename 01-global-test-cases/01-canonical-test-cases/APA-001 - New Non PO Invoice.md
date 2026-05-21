# APA-001 - New Non PO Invoice

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ap-user
- Role Name: AP Processor

## Canonical Metadata
- Case ID: `APA-001`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `1`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `AP Processor`
- Supporting roles: `Delivery Consultant`
- Expected first handoff target: `Delivery Consultant`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Start entry point is strictly `AP Tasks > New Invoices`.
- Do not create AP Non-PO invoices from Search queues or detail-search tabs.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APA-001-S01 | AP Processor | `{username_for_role}` | Open `AP Tasks > New Invoices` for module `ap-automation`. | Entry gate is valid and case context is loaded from `AP Tasks > New Invoices`. |  |  | APA-001 |
| APA-001-S02 | AP Processor | `{username_for_role}` | Execute task `New Non PO Invoice`. | Action is saved/applied with no blocking validation errors. |  |  | APA-001 |
| APA-001-S03 | AP Processor | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `A new invoice received through the cloud email collector is sent to AP Essentials for capture, and subsequently arrives in SoftCo with the status **New Non-PO**.` |  |  | APA-001 |
| APA-001-S04 | AP Processor | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-001 |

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



