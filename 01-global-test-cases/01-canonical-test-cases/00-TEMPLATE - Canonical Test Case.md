# {CASE-ID} - {Scenario Name}

## Test Case Assigned User and Role Name
- Test Case Assigned User: {global_agent_basename | not-defined-in-00-global-agents}
- Role Name: {Primary Role}

## Canonical Metadata
- Case ID: `{CASE-ID}`
- Name: `{Scenario Name}`
- Module: `{module-slug}`
- Scenario Status: `{Executable|Non-active (scaffold)}`
- Legacy Ref: `{legacy-ref}`  # optional

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{customer}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{customer}/schemas/rule-actions.xml`
- Rule: {1 sentence: how schema/rule values constrain routing/field validation/status checks}

## Actor Model (Global Roles)
- Primary role: `{Primary Role}`
- Supporting roles: `{Role, Role, ... | None}`
- Expected first handoff target: `{Role|None}`

## Credentials (Runtime Rule)
- Username source: `02-customers/{customer}/customer-mapping.yaml`
- Password source: external secret referenced by `secret_ref` in `customer-mapping.yaml`
- Fail-closed rule: missing `username` or `secret_ref` for the acting role => FAIL before Step 1

## Preconditions
- Environment guardrail: {non-production rule / approved exception}
- Start entry point: {exact module/queue/page name}
- Org context: `{ORG}` {and how to confirm}
- Access: {queues/pages that must be visible}
- Required seeded master data: {exact identifiers}

## Runtime Data Bindings
- Customer data file(s): `{path}`, `{path}`
- Document inputs (if any): `{path}`, `{manifest path}`
- Required variables:
- `{binding_key_1}`: {meaning}
- `{binding_key_2}`: {meaning}
- Tracking key format: `TEST-{scenario}-{run}`

## Failure Taxonomy
- Known failure ids:
- `precondition_failed`
- `data_binding_missing`
- `access_missing_queue`
- `queue_scope_violation`
- `missing_ui_action`
- `validation_failed`
- `timeout_waiting_job`
- `unexpected_status`
- `handoff_proof_failed`
- Unknown failure fallback: `unknown_failure`
- Fail-fast rule: first failure stops scenario; record `failed_step`, `finding_id`, `failure_reason`, `required_action`, `evidence_ref`

## Handoff Model
- Handoff type: `{task_handoff|automatic_handoff|none}`
- Work item identity: {what ID proves the same item moved}
- From -> To: `{from_role} / {from_queue_or_state}` -> `{to_role} / {to_queue_or_state}`
- Proof required: {what the next role must see + where + expected state/owner}

## Execution Steps
| Step ID | Actor Role | Assigned Agent User | Username (Runtime) | UI Action(s) | Inputs (Bindings) | Validation | Expected Outcome | Evidence | On Fail (finding_id) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {CASE-ID}-S01 | {Primary Role} | {global_agent_basename} | `{username_for_role}` | {entry_ui_action} | {bindings} | {context assertion(s)} | {agent is at required start entry point} | {queue/state/org proof} | access_missing_queue |
| {CASE-ID}-S02 | {Primary Role} | {global_agent_basename} | `{username_for_role}` | {state_change_ui_action(s)} | {bindings} | validate(schema, level, data): {what} | {explicit expected result; never blank} | {live ID captured} | validation_failed |
| {CASE-ID}-S03 | {Primary Role} | {global_agent_basename} | `{username_for_role}` | {optional for observational step} | {bindings} | {status/state checks} | {explicit expected status/state} | {before/after proof} | unexpected_status |
| {CASE-ID}-S04 | {From Role} | {agent} | `{username_for_role}` | {handoff action OR "system auto-handoff observed"} | {work item ID} | {handoff trigger proof} | {handoff released from from-queue/state} | {owner/queue before+after} | missing_ui_action |
| {CASE-ID}-S05 | {To Role} | {agent} | `{username_for_role}` | {queue open / refresh action} | {work item ID} | {proof of receipt} | {handoff received by next role} | {queue/state/owner proof} | handoff_proof_failed |

## Pass / Fail Rules
- PASS: all steps complete in order; validations pass; expected outcomes met; handoff proof captured if `Handoff type != none`.
- FAIL: any step cannot be completed as written; any validation failure; any missing required UI action; any queue-scope violation; any handoff proof failure.

## Evidence Required
- Before/after owner, queue, and state for each state-changing step
- Tracking value used for this run and the live work item ID(s)
- Validation outputs (what was validated, result)
- Handoff proof (expected vs actual)

## Notes
- This template intentionally does not include customer reporting/state mapping. Treat reporting as a separate work item.

