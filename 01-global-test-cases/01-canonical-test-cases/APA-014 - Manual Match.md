# APA-014 - Manual Match

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ap-user
- Role Name: AP Processor

## Canonical Metadata
- Case ID: `APA-014`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `14`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `AP Processor`
- Supporting roles: `Receiver`
- Expected first handoff target: `Receiver`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{scenario}-{run}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APA-014-S01 | AP Processor | `{username_for_role}` | Enter scenario through required queue/entry point for module `ap-automation`. | Entry gate is valid and case context is loaded. |  |  | APA-014 |
| APA-014-S02 | AP Processor | `{username_for_role}` | Execute task `Manual Match`. | Action is saved/applied with no blocking validation errors. |  |  | APA-014 |
| APA-014-S03 | AP Processor | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Process invoice for multi line order (same line values) for one line. Run **IS job 412_preMatchAndMatchInvoice** Selective Route is **Manual Match required** queue. Invoice matched manually sent back for auto match (and then confirmation - 2Way Matching Only)` |  |  | APA-014 |
| APA-014-S04 | AP Processor | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-014 |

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



