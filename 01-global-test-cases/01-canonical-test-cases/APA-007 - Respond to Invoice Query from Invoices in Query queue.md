# APA-007 - Respond to Invoice Query from Invoices in Query queue

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Query Responder

## Canonical Metadata
- Case ID: `APA-007`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `7`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Query Responder`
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
| APA-007-S01 | Query Responder | `{username_for_role}` | Enter scenario through required queue/entry point for module `ap-automation`. | Entry gate is valid and case context is loaded. |  |  | APA-007 |
| APA-007-S02 | Query Responder | `{username_for_role}` | Execute task `Respond to Invoice Query from Invoices in Query queue`. | Action is saved/applied with no blocking validation errors. |  |  | APA-007 |
| APA-007-S03 | Query Responder | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Log in as the designated query user to respond to the query. The invoice is in the **Invoices in Query** queue, and the associated Query Comment becomes visible when response is sent.` |  |  | APA-007 |
| APA-007-S04 | Query Responder | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | APA-007 |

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



