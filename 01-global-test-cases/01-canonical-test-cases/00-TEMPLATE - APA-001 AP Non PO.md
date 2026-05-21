# APA-001 - New Non PO Invoice (AP Non-PO)

## Test Case Assigned User and Role Name
- Test Case Assigned User: auto-ap-user
- Role Name: AP Processor

## Canonical Metadata
- Case ID: `APA-001`
- Name: `New Non PO Invoice`
- Module: `ap-automation`
- Scenario Status: `Executable`
- Legacy Ref: `1`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: Use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `AP Processor`
- Supporting roles: `Delivery Consultant`
- Expected first handoff target: `Delivery Consultant`

## Credentials (Runtime Rule)
- Username source: `02-customers/{customer}/customer-mapping.yaml`
- Password source: external secret referenced by `secret_ref` in `customer-mapping.yaml`
- Fail-closed rule: missing `username` or `secret_ref` for the acting role => FAIL before Step 1

## Preconditions
- Start entry point: `AP Tasks > New Invoices` (strict).
- Queue discipline: all AP Non-PO execution must remain in `AP Tasks > New Invoices` (fail-closed if context changes).
- Org context required: `{org_from_binding}` (example: SoftCoOps uses `AUTO`).
- Seeded master data available: `{vendor_identifier}` (example: `TEST-VENDOR-001`).
- Creation mode decision (choose one; do not mix in a single run):
- Mode A (Wave 1 template testing): `existing_case_id` is provided and visible in `AP Tasks > New Invoices`.
- Mode B (true create-from-scratch): stable UI create path exists from `AP Tasks > New Invoices`.

## Runtime Data Bindings
- Customer data file(s): `02-customers/{customer}/data/ap-non-po.yaml`
- Document inputs (if any): `02-customers/{customer}/data/non_po_invoices/manifest.yaml`
- Required variables:
- `org`: target org for the AP Non-PO flow
- `existing_case_id`: optional, for Mode A
- `vendor_identifier`: vendor code to use
- `document_path`: invoice document path to upload/use
- Tracking key format: `TEST-{scenario}-{run}`

## Failure Taxonomy
- Known failure ids:
- `precondition_failed`
- `access_missing_new_invoices`
- `queue_scope_violation`
- `missing_ui_action`
- `data_binding_missing`
- `validation_failed`
- `unexpected_status`
- `handoff_proof_failed`
- Unknown failure fallback: `unknown_failure`
- Fail-fast rule: first failure stops scenario; record `failed_step`, `finding_id`, `failure_reason`, `required_action`, `evidence_ref`

## Handoff Model
- Handoff type: `automatic_handoff`
- Work item identity: `{case_id_or_invoice_id}`
- From -> To: `AP Processor / New Invoices` -> `Delivery Consultant / {TBD queue/state}`
- Proof required: Delivery Consultant can see the same work item ID in the expected queue/state and the item status matches schema/rule expectations.

## Execution Steps
| Step ID | Actor Role | Assigned Agent User | Username (Runtime) | UI Action(s) | Inputs (Bindings) | Validation | Expected Outcome | Evidence | On Fail (finding_id) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| APA-001-S01 | AP Processor | auto-ap-user | `{username_for_role}` | `open_new_invoices_queue(page)` | none | `assert_new_invoices_context(page)` | Agent is in `AP Tasks > New Invoices` and queue scope is valid. | Screenshot/ref of queue + visible New Invoices context. | access_missing_new_invoices |
| APA-001-S02 | AP Processor | auto-ap-user | `{username_for_role}` | `assert_new_invoices_context(page)` | `org` | validate(schema, level, data): org context | Org context is set/confirmed to `{org}` for this scenario. | Screenshot/ref showing org value and current queue. | validation_failed |
| APA-001-S03 | AP Processor | auto-ap-user | `{username_for_role}` | Mode A: `open_case_from_new_invoices(page, existing_case_id)` | `existing_case_id` | validate(schema, level, data): case opened | The work item opens from `AP Tasks > New Invoices` without leaving queue scope. | Screenshot/ref showing opened case header with ID visible. | queue_scope_violation |
| APA-001-S04 | AP Processor | auto-ap-user | `{username_for_role}` | Mode B: `create_non_po_invoice_from_scratch(page, document_path)` | `document_path`, `vendor_identifier` | validate(schema, level, data): header+row created | New Non-PO invoice header and at least one invoice row are created from scratch before submit. | Screenshot/ref of header fields + at least one row + captured live ID. | missing_ui_action |
| APA-001-S05 | AP Processor | auto-ap-user | `{username_for_role}` | `{submit_non_po_invoice_action_TBD}` | `{tracking_value}` | validate(schema, level, data): post-submit status | Invoice transitions to expected status (target: `New Non-PO`, per schema/rule checks). | Screenshot/ref of status + ID + tracking value location. | unexpected_status |
| APA-001-S06 | Delivery Consultant | {dc_agent_user} | `{dc_username}` | `{dc_queue_open_action_TBD}` | `{case_id_or_invoice_id}` | validate(schema, level, data): handoff proof | Delivery Consultant handoff is proven (same work item visible in expected queue/state). | Evidence of next-role queue visibility + same ID + state/owner. | handoff_proof_failed |

## Pass / Fail Rules
- PASS: all steps complete in order; validations pass; expected outcomes met; status reaches expected `New Non-PO`; handoff proof captured.
- FAIL: precondition fails; queue scope violated; missing UI action; validation fails; expected status not met; handoff proof fails.

## Evidence Required
- Proof of `AP Tasks > New Invoices` context (before each critical action)
- Tracking value used and the live work item ID (case/invoice)
- Header + at least one row proof (create-from-scratch requirement)
- Post-submit status proof (`New Non-PO` expectation)
- Handoff proof to Delivery Consultant (same ID, expected queue/state/owner)

## Notes
- AP UI action module: `01-global-test-cases/02-ui-actions/ap/invoice-actions.py`
- `create_non_po_invoice_from_scratch(...)` is currently fail-closed until a stable UI create path is mapped.
- This draft intentionally does not define customer reporting/state mapping.

