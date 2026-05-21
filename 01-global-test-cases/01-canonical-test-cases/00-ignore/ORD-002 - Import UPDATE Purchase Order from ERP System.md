# ORD-002 - Import UPDATE Purchase Order from ERP System

## Test Case Assigned User and Role Name
- Test Case Assigned User: not-defined-in-00-global-agents
- Role Name: Integration Admin

## Canonical Metadata
- Case ID: `ORD-002`
- Module: `orders`
- Scenario Status: `Executable`
- Legacy Ref: `2`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `Integration Admin`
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
| ORD-002-S01 | Integration Admin | `{username_for_role}` | Enter scenario through required queue/entry point for module `orders`. | Entry gate is valid and case context is loaded. |  |  | ORD-002 |
| ORD-002-S02 | Integration Admin | `{username_for_role}` | Execute task `Import UPDATE Purchase Order from ERP System`. | Action is saved/applied with no blocking validation errors. |  |  | ORD-002 |
| ORD-002-S03 | Integration Admin | `{username_for_role}` | Validate expected result using scenario data and schema abstraction references. | `Source files transferred via SFTP to \input\transactiondata\poData
Run 307_ERPPODataImport IS job and check no unexpected errors during import. Order available in Search > Orders. Order data validated to source file, no data missing. Previous Revision shows original Order data` |  |  | ORD-002 |
| ORD-002-S04 | Integration Admin | `{username_for_role}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | ORD-002 |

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



