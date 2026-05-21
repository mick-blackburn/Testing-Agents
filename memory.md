# Repository Memory

## Update Rules
Use this file as the first update point whenever a process, role behavior, evidence rule, or customer-specific pattern is confirmed.

Update sequence:

1. Record the confirmed knowledge here.
2. Update the impacted global role, stage, or shared prompt.
3. Update the impacted standard module playbook.
4. Update the impacted customer override or test-data binding.

Entry schema:

| Field | Meaning |
| --- | --- |
| `memory_id` | Stable reference for the knowledge entry |
| `confirmed_on` | Date the rule was confirmed |
| `scope` | `global` or customer-qualified |
| `applies_to` | Roles, modules, or customers affected |
| `statement` | Confirmed fact or working rule |
| `source` | Where the rule came from |
| `follow_on_update` | Which docs should be aligned after memory changes |

## Confirmed Process Knowledge
| memory_id | confirmed_on | scope | applies_to | statement | source | follow_on_update |
| --- | --- | --- | --- | --- | --- | --- |
| MEM-001 | 2026-03-18 | global | all modules | Repository targets non-production testing only. | Working rule confirmed during planning | All environment docs and prompts |
| MEM-002 | 2026-03-18 | global | all environments | Environment URLs must contain `-uat` or `-test` or the agent must refuse execution. | Working rule confirmed during planning | Environment details, access notes, shared prompts |
| MEM-003 | 2026-03-18 | global | all agents | Wave 1 execution is sequential with explicit handoffs, not parallel multi-user activity. | Working rule confirmed during planning | Stage orchestration and role prompts |
| MEM-004 | 2026-03-18 | global | all roles | Agents are modeled as real in-system users with permissions, queues, and audit traces. | Working rule confirmed during planning | Role library, customer user mapping, evidence templates |
| MEM-040 | 2026-03-24 | global | AP Non-PO scenarios | Non-PO execution must start from `AP Tasks > New Invoices`; if this queue is not visible to the acting AP user, the scenario fails and the required outcome is user access remediation. | SoftCoOps AP Non-PO execution rule confirmation | AP processor prompt, scenario execution prompt, findings and test report rules |
| MEM-041 | 2026-03-24 | global | AP Non-PO scenarios | AP Non-PO execution creates invoice content from scratch: agent must create both invoice header and at least one invoice row before submission. | SoftCoOps execution rule confirmation | AP processor prompt, scenario execution prompt, scenario data mapping |
| MEM-046 | 2026-03-24 | global | AP Non-PO queue discipline | AP Non-PO execution is rigidly restricted to `AP Tasks > New Invoices`; if execution context moves to any other queue or search view, the run is an immediate failure and must restart from `New Invoices`. | User directive during SoftCoOps live run | Orchestrator prompt, scenario execution prompt, AP processor prompt, runtime findings |
| MEM-047 | 2026-03-24 | global | AP Non-PO runtime guardrails | AP Non-PO queue discipline is fail-closed at action level: agents must call `open_new_invoices_queue()` and `assert_new_invoices_context()` before each AP Non-PO action. | User directive to make New Invoices rigid | AP invoice UI actions, AP processor prompt, scenario execution prompt, run prompt |
| MEM-048 | 2026-03-24 | customer-qualified | SoftCoOps AP Non-PO execution | For Wave 1 template testing, SoftCoOps can use a user-uploaded Non-PO case in org `AUTO` (for example case `103099`) opened strictly from `AP Tasks > New Invoices` and completed using preparation-seeded `TEST-VENDOR-001` and `TEST-PROD-*` identifiers. | User directive during live execution | SoftCoOps customer data, AP processor prompt, scenario execution prompt, test report |
| MEM-049 | 2026-03-25 | global | canonical test case governance | Canonical markdown case files under `01-standard-system/08-scenarios/canonical-cases/cases` are the behavioral source of truth; role-index files are navigation views only and must not duplicate or alter behavior. | User direction to keep tests global and canonical | Run prompt, orchestrator prompt, scenario execution prompt, case generation scripts |
| MEM-050 | 2026-03-25 | global | schema abstraction inputs | UI-processing abstraction values for runtime validation are sourced from customer schema files `02-customers/{customer}/schemas/workflow-schema.xml` and `02-customers/{customer}/schemas/rule-actions.xml`, referenced from canonical case definitions. | User direction to include customer schema location in test case model | Canonical case schema references, scenario execution prompt, validation workflow |
| MEM-051 | 2026-03-27 | global | system onboarding setup | System-solution onboarding must start from the canonical prompt template `00-global-agents/system-solution-setup-prompt-template.md` so setup remains global-first, prompt-driven, and deterministic. | User request to document setup prompt from template basis | Repo readme, onboarding workflow, future implementation prompts |
| MEM-005 | 2026-03-18 | customer-qualified | SoftCoOps | SoftCoOps wave 1 uses one cross-module verifier user. | SoftCoOps setup decision | SoftCoOps test-user matrix and role overrides |
| MEM-006 | 2026-03-18 | customer-qualified | SoftCoOps | SoftCoOps wave 1 uses one cross-module approver user. | SoftCoOps setup decision | SoftCoOps test-user matrix and role overrides |
| MEM-007 | 2026-03-18 | global | all customer packs | Passwords must not be stored in markdown. Only aliases and secret references are permitted. | Working rule confirmed during planning | Access notes, test-user matrices, customer docs |
| MEM-008 | 2026-03-18 | global | offline or email scenarios | Offline and email-driven scenarios remain scaffold-only in wave 1. | Working rule confirmed during planning | Scenario catalogs and customer role overrides |

## Confirmed Agent Rules
| memory_id | confirmed_on | scope | applies_to | statement | source | follow_on_update |
| --- | --- | --- | --- | --- | --- | --- |
| MEM-009 | 2026-03-18 | global | verifier and approver | Reusable role agents are global library assets, not customer-local definitions. | Repo operating model | Global role library and customer override packs |
| MEM-010 | 2026-03-18 | global | all role prompts | Prompts must stop at role-owned boundaries and prove the handoff state before ending. | Repo operating model | Role prompts and evidence checklists |
| MEM-036 | 2026-03-24 | global | all agent sessions | Every agent session must end with explicit logout and logout confirmation before control returns to orchestrator or user. | SoftCoOps interruption learning | Shared prompts and all role execution prompts |
| MEM-037 | 2026-03-24 | global | all customer mappings | Role execution must fail closed unless both `username` and `secret_ref` are populated for the acting alias in `customer-mapping.yaml`. | SoftCoOps AP non-PO execution readiness check | Run prompt and customer mapping quality checks |
| MEM-039 | 2026-03-24 | global | windows credential storage | `secret_ref` targets for Windows Credential Manager should use cmdkey-safe slug format (for example `testing-agents-softcoops-auto-ap-user`) rather than slash-delimited paths. | SoftCoOps credential provisioning execution | Customer mappings and credential setup SOP |

## Confirmed Evidence Rules
| memory_id | confirmed_on | scope | applies_to | statement | source | follow_on_update |
| --- | --- | --- | --- | --- | --- | --- |
| MEM-011 | 2026-03-18 | global | all executed tests | Every test record must capture acting user alias, role-agent, before owner, after owner, expected handoff, actual handoff, evidence refs, and live runtime IDs. | Output model decision | Output templates and evidence rules |
| MEM-012 | 2026-03-18 | global | all scenarios | Reusable library test IDs must remain separate from runtime transaction identifiers. | Output model decision | Scenario catalogs and transaction register |

## Customer-Qualified Notes
| memory_id | confirmed_on | scope | applies_to | statement | source | follow_on_update |
| --- | --- | --- | --- | --- | --- | --- |
| MEM-013 | 2026-03-18 | customer-qualified | SoftCoOps | SoftCoOps sample environment pack is seeded from workbook source material rather than live tenant scraping. | Initial repository seed | SoftCoOps source index and test-data notes |
| MEM-014 | 2026-03-18 | customer-qualified | SoftCoOps | SoftCoOps active module scope is based on the workbook `Modules in Use` sheet. | Workbook source | SoftCoOps modules-in-scope and module packs |
| MEM-015 | 2026-03-18 | customer-qualified | SoftCoOps | The sample workbook provides a compact operational user set, so several role agents are temporarily bound to shared aliases until dedicated accounts are provisioned. | Workbook source plus customer-pack design | SoftCoOps test-user matrix and role overrides |
| MEM-016 | 2026-03-18 | global | all customer packs | Customer environment URLs should live in the customer `environment-details.md` file as the working source of truth; spreadsheets remain seed sources only. | Low-maintenance repo rule confirmed during implementation | Customer environment docs and source indexes |
| MEM-017 | 2026-03-18 | customer-qualified | SoftCoOps environment access | `https://softcoops.softco.com:8443/softco/` is the only approved SoftCoOps exception to the normal `-uat` or `-test` URL naming guardrail and is the authorized delivery sandbox. | User-approved sandbox exception plus live discovery | SoftCoOps environment details and access notes |
| MEM-018 | 2026-03-18 | customer-qualified | SoftCoOps login surface | The live SoftCoOps sandbox used a native username and password login form with no visible pre-auth org selector or SSO button, and reported version `10.9.1` during discovery. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps environment details and access notes |
| MEM-019 | 2026-03-18 | customer-qualified | SoftCoOps shared access behavior | Reusing the same sandbox alias in parallel sessions can trigger an `Other open sessions detected` dialog that must be dismissed before folder or queue navigation. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps access notes and role overrides |
| MEM-020 | 2026-03-18 | customer-qualified | SoftCoOps requisitioner personas | `Auto eReq User` lands in `Procurement` with requisition, verify, approve, receipt, and monitoring queues, while `Auto PAS User` lands in `Pre-Approved Spend` with draft, verify, approve, monitoring, and expanded PAS task folders. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps requisitioner override and org map |
| MEM-021 | 2026-03-18 | customer-qualified | SoftCoOps AP persona | `Auto AP User` lands in `AP Automation` with receipt, confirm, verify, approve, query, and monitoring/search folders, including `Search My Invoices` and custom `zTest` folders. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps AP Processor override |
| MEM-022 | 2026-03-18 | customer-qualified | SoftCoOps contract persona | `Auto Contract User` lands in `Contract` with `Contract Workflow` -> `My Contract Tasks` -> `Contracts for Processing` plus `My Monitoring`. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps Contract Manager override |
| MEM-023 | 2026-03-18 | customer-qualified | SoftCoOps shared verifier and approver personas | `Auto Verifier` and `Auto Approver` expose a shared top-level module strip for `Procurement`, `AP Automation`, `Contract`, and `Pre-Approved Spend`. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps verifier and approver overrides |
| MEM-024 | 2026-03-18 | customer-qualified | SoftCoOps discovery blockers | The first live discovery routes for `POs to Receipt`, `All Pre-Approved Spend`, `Search My Invoices`, `Contracts for Processing`, `Reqs to Verify`, and `Reqs to Approve` all reached empty result sets with `No cases available`, so no runtime IDs or handoff proofs were available on `2026-03-18`. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps role overrides, test-data notes, and future seed planning |
| MEM-025 | 2026-03-18 | customer-qualified | SoftCoOps org context | `AUTO` was directly observed in-app during discovery; `AUTO1` remains workbook-backed but not directly observed in this pass, and `AUTO2` remains unconfirmed. | `2026-03-18-credential-persona-discovery` run pack | SoftCoOps org map and test-data notes |
| MEM-026 | 2026-03-18 | global | all customer packs | Customer scope should be selected in a workbook and generated into customer config, rather than typed manually into markdown. | Scale model confirmed during implementation | Scope library, customer scope workbooks, generated configs |
| MEM-027 | 2026-03-18 | global | delivery consultant setup | Delivery Consultant onboarding should follow the global setup SOP and checklist, and only hand into execution after the ready-to-run gate is complete. | Operating model confirmed during implementation | Delivery Consultant role pack, repo charter, scope-library overview |
| MEM-028 | 2026-03-24 | global | all customer runtime packs | `preparation_only` runs must update runtime state in `execution-state.json` and append cumulative outcome in `test-report.json`, then stop before scenario execution. | SoftCoOps preparation-only execution confirmation | Run prompt, orchestrator prompt, customer runtime files |
| MEM-029 | 2026-03-24 | global | all customer credentials | Customer files store alias, username, and `secret_ref` only; passwords are stored in an external encrypted credential store and never committed to repo artifacts. | SoftCoOps credential-handling confirmation | customer-mapping, run prompt, preparation-agent prompt |
| MEM-030 | 2026-03-24 | customer-qualified | SoftCoOps preparation login | SoftCoOps preparation login now uses `Auto Setup` with external secret target `wincred://testing-agents-softcoops-auto-setup`. | Credential provisioning confirmation | SoftCoOps customer-mapping and run activation notes |
| MEM-031 | 2026-03-24 | global | preparation-agent master data setup | Supplier master data setup must filter Type to `Supplier`, then write the same value in both supplier list option fields. | SoftCoOps setup rule confirmation | Preparation prompt, handoff rules, UI actions, evidence checklist |
| MEM-032 | 2026-03-24 | global | preparation-agent master data setup | All preparation master data must be created and validated under organisation `MAIN`. | SoftCoOps setup rule confirmation | Preparation prompt, handoff rules, UI actions, master-data definitions |
| MEM-033 | 2026-03-24 | global | preparation-agent product setup | Product master data setup must always run under organisation `MAIN` and be validated in that same organisation context. | SoftCoOps setup rule confirmation | Preparation prompt, handoff rules, evidence checklist, master-data definitions |
| MEM-034 | 2026-03-24 | customer-qualified | SoftCoOps live preparation run | Live preparation run `RUN-20260324-161302` passed supplier setup under `MAIN` but failed product setup because the current eReq Products `New` action opened product-list definition flow instead of executable product-item setup. | Live preparation execution evidence | SoftCoOps findings, test-report, and product setup path design |
| MEM-035 | 2026-03-24 | customer-qualified | SoftCoOps live preparation run | Live continuation run `RUN-20260324-162630` confirmed product setup succeeds in `eReq > Products > P2PProducts > List items` by creating `TEST-PROD-2WAY` and `TEST-PROD-3WAY` under `main main` (`MAIN` context). | Live preparation execution evidence | Preparation prompt, handoff rules, evidence checklist, and SoftCoOps runtime report |
| MEM-038 | 2026-03-24 | customer-qualified | SoftCoOps role mappings | After AP Non-PO testing completes and role bindings are validated, SoftCoOps role-user mapping rules should be promoted from customer binding to global mapping guidance. | User direction for scale-out | Global mapping standard and shared prompts |
| MEM-042 | 2026-03-24 | customer-qualified | SoftCoOps AP Non-PO data input | Non-PO source invoice documents for SoftCoOps are loaded from `02-customers/softcoops/data/non_po_invoices` and used as upload/input artifacts during AP Non-PO creation. | User-provided customer data folder | SoftCoOps customer mapping, AP execution prompt, and data manifest |
| MEM-043 | 2026-03-24 | customer-qualified | SoftCoOps AP Non-PO live execution | Live AP Non-PO rerun confirmed `AP Tasks > New Invoices` visibility for `Auto AP User`, but create-from-scratch flow still failed because no executable UI action path was available to create new header + row from that queue. | SoftCoOps live run `RUN-20260324-171026` | SoftCoOps findings, AP UI action library, and Non-PO execution path definition |
| MEM-044 | 2026-03-24 | customer-qualified | SoftCoOps AP Non-PO org context | For SoftCoOps AP Non-PO upload and creation flow, use organisation `AUTO` (`AUTO Automation Test`) rather than `MAIN`. | User correction during live execution | SoftCoOps mapping, data manifest, and AP Non-PO run notes |
| MEM-045 | 2026-03-24 | customer-qualified | SoftCoOps AP Non-PO upload execution | `New Invoices > New > Invoice (Advanced)` is available for `Auto AP User`, but this Codex Playwright runtime can only upload files from `C:\\Windows\\System32`, blocking upload of repository-sourced invoice files in live run `RUN-20260324-171536`. | SoftCoOps live run evidence | SoftCoOps findings, runtime notes, and execution environment guidance |

## Open Questions
- Confirm when SoftCoOps offline or email-driven approval flows should move from scaffold to active scope.
- Confirm whether future customers should share the single-verifier and single-approver pattern or split by domain.
- Confirm what dedicated service access, if any, should back `Integration Admin` when Administration or ERP Integration becomes active scope.
