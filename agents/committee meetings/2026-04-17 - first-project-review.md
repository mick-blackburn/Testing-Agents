# Committee Meeting: First Project Review

Date: 2026-04-17
Project: Testing-Agents

## Attendees / Personas

- presenter
- tech-lead-senior-engineer
- security-agent
- delivery-manager
- principal-consultant-data-quality
- product-manager
- ai-expert
- memory-curator

## Decision Question

- Is the current Testing-Agents repository ready for reliable prompt-driven expansion and broader execution beyond the existing narrow SoftCoOps path?

## Presenter Briefing

### Confirmed Context

- The repo is positioned as prompt-driven autonomous process testing with a strong global-versus-customer separation model.
- Global roles currently live as flat markdown prompt files in `00-global-agents/`.
- Canonical cases, UI actions, and validation logic live under `01-global-test-cases/`.
- SoftCoOps is the most evidence-rich active customer pack and the current `run-config.yaml` is scoped to AP Automation scenario `APA-001`.
- Runtime evidence shows preparation passed, but the scoped AP Non-PO execution path failed across access, missing UI action, and upload-environment constraints.

### Assumptions

- Assumption: Medium confidence
  Root Cause: Only one active customer pack is currently rich enough to anchor the review.
  Impact: Some governance decisions may need revisiting when additional customers become active.
  Suggested Fix: Re-run the committee after another customer pack reaches comparable maturity.

## Summary Of Evidence

- `00-readme.md` describes the intended repository model and entry points.
- `00-global-agents/preparation-agent.md` and `00-global-agents/auto-ap-user.md` define current role execution contracts.
- `01-global-test-cases/01-canonical-test-cases/00-README.md` defines canonical-case and credential-source rules.
- `01-global-test-cases/02-ui-actions/ap/invoice-actions.py` and `admin/master-data-actions.py` define the current UI abstraction layer.
- `02-customers/softcoops/agent-account-setup.yaml`, `run-config.yaml`, `execution-state.json`, and `test-report.json` show the active customer contract and latest runtime outcomes.

## Individual Critiques

### Tech Lead / Senior Engineer

- The operating model is coherent, but repo structure references have drifted far enough that maintainers could follow paths that do not exist.
- The AP Non-PO path is knowingly blocked by an unimplemented action, so the current `full_execution` target is not truly executable.

### Security Agent

- Secret handling is disciplined, but credential-source naming drift creates avoidable ambiguity around the authoritative file for user resolution.
- I oppose broadening execution until the path and contract drift is cleaned up because unclear execution sources weaken fail-closed behavior.

### Delivery Manager

- The repo has a viable foundation, but delivery readiness is overstated while the default scoped scenario is still blocked.
- The current state is acceptable for controlled refinement, not for claiming a stable repeatable runbook.

### Principal Consultant / Data Quality

- Runtime evidence is unusually strong for one customer, but the architecture map between prompts, cases, UI actions, and customer state is still too implicit.
- This makes it harder to prove where a change belongs and whether a rule is global or customer-specific.

### Product Manager

- The project value proposition is clear for deterministic testing, but discoverability of the actual execution path is weak because the docs and the live tree disagree.
- The next increment should improve navigability and runnable scope before expanding features.

### AI Expert

- The prompt-first design is a strength and should be preserved.
- The bigger risk is not model behavior yet; it is prompt-to-file drift that makes the system harder for future agents to execute correctly.

### Memory Curator

- This review repeated the need for a durable architecture map and clearer promotion rules from customer evidence into global standards.
- The repeated gap justifies a proposal-only persona candidate focused on architecture-map stewardship.

## Critical Blockers

- Blocker 1: Core path and entry-point documentation points to files and folders that do not exist in the live repo.
- Blocker 2: The currently scoped `full_execution` customer scenario `APA-001` is still not executable end to end.
- Blocker 3: Credential-source naming is inconsistent across canonical docs, prompts, and customer files.

## Top 5 Issues

1. Severity: High
   Status: Confirmed
   Root Cause: Core repo documentation still references an older structure such as `00-global-agents/03-shared-prompts/`, `03-ui-actions/`, and `customer-mapping.yaml`, while the live repository uses flat role files, `01-global-test-cases/02-ui-actions/`, and `agent-account-setup.yaml`.
   Impact: New contributors and future agents can follow non-existent paths, misread the execution contract, and implement fixes in the wrong place.
   Suggested Fix: Reconcile `00-readme.md`, role prompts, and canonical docs to one live structure and one naming contract.

2. Severity: High
   Status: Confirmed
   Root Cause: The default SoftCoOps `full_execution` scope targets `APA-001`, but runtime evidence shows repeated failure and the required AP create-from-scratch UI action remains intentionally unimplemented.
   Impact: The project's primary runnable customer path is not truly runnable, which weakens delivery confidence and creates false readiness signals.
   Suggested Fix: Either implement the missing AP action and unblock upload execution, or change the default scope to a path that can currently pass.

3. Severity: High
   Status: Confirmed
   Root Cause: Credential resolution guidance points to `customer-mapping.yaml`, but the active customer pack stores the real contract in `agent-account-setup.yaml`.
   Impact: The fail-closed credential rule becomes harder to trust because the authoritative source file is unclear.
   Suggested Fix: Standardize on one filename and update every doc, prompt, and case reference to match it.

4. Severity: Medium
   Status: Confirmed
   Root Cause: The project still lacks a compact architecture map tying global prompts, canonical cases, UI actions, validation logic, and customer runtime artifacts together.
   Impact: Reviews and future changes depend too heavily on oral memory and broad repo familiarity, increasing the chance of boundary mistakes.
   Suggested Fix: Add one architecture-map document or equivalent index that links the core execution surfaces and their ownership boundaries.

5. Severity: Medium
   Status: Confirmed
   Root Cause: The UI abstraction layer still contains brittle implementation details, including hardcoded GWT-style element IDs in master-data actions.
   Impact: A minor UI change can silently break preparation flows even when the higher-level prompt contract remains correct.
   Suggested Fix: Prefer more stable role-, label-, or contextual selectors where possible and document any unavoidable brittle selectors as explicit risk.

## Trade-Off Decision

- Decision: Preserve the prompt-driven operating model and global-versus-customer split, but pause broader execution expansion until the repo's structural contract and current runnable scope are made truthful.
- Rejected alternative: Expanding features now while leaving the drift in place would create faster short-term progress but weaker future determinism.

## Recommended Next Actions

- Align all structure references in `00-readme.md`, prompt files, and canonical docs with the live filesystem.
- Decide whether `agent-account-setup.yaml` or `customer-mapping.yaml` is the authoritative credential contract and normalize the repo around that choice.
- Implement or deliberately defer `create_non_po_invoice_from_scratch()` and make the default customer scope reflect reality.
- Add a concise architecture map linking prompts, canonical cases, UI actions, validation, and customer runtime artifacts.
- Review brittle selectors in the UI action layer and harden the most critical ones first.

## Owner And Acceptance Checks

- Owner: Repository architecture maintainer
  Acceptance check: `00-readme.md` and core prompt docs reference only live paths and live filenames.
- Owner: Customer contract owner
  Acceptance check: exactly one documented credential-source contract exists and SoftCoOps follows it without alias ambiguity.
- Owner: AP UI action owner
  Acceptance check: `APA-001` can either pass end to end or is no longer the default `full_execution` target.
- Owner: Committee / knowledge steward
  Acceptance check: a durable architecture map exists and is linked from committee guidance or repo entry docs.

## Scores

- presenter: 6/10 - Strong operating model and memory discipline, but truth-in-structure is drifting.
- tech-lead-senior-engineer: 4/10 - The architecture intent is good, but the runnable and documented paths are not aligned.
- security-agent: 5/10 - Secret storage discipline is good, but contract ambiguity remains a fail-closed risk.
- delivery-manager: 4/10 - Default execution scope is not honestly delivery-ready yet.
- principal-consultant-data-quality: 5/10 - Runtime evidence is good for one customer, but governance linkage is still thin.
- product-manager: 5/10 - The value is clear, but discoverability and execution trust need improvement.
- ai-expert: 6/10 - Prompt-first design is sound, but knowledge drift is the current bottleneck.

- Average score: 5.0/10
- Readiness verdict: Not Ready

## Final Decision And Confidence

- Final decision: Do not broaden execution claims yet. Continue with targeted remediation while preserving the current prompt-first architecture.
- Confidence: Medium

## Unresolved Questions

- Which file should become the authoritative customer credential and role-mapping contract?
- Should the architecture map live in repo root docs, the committee pack, or both?
- Is the AP Non-PO upload limitation fundamentally a tool/runtime constraint or a temporary environment-specific limitation?

## Follow-Ups

- Use this review as the baseline for the next committee session after the first path-contract cleanup pass.
- Re-run the committee when the credential contract is normalized or the AP Non-PO path changes materially.
- Keep persona growth proposal-only until repeated gaps clearly justify a new role.

## Memory Delta

- Added stable guidance that path-contract drift is a blocker, not a cosmetic issue.
- Recorded repeated architecture-map and promotion-rule gaps.
- Proposed a new architecture-steward persona as proposal only; no new persona file created.
- Approved updates to all current persona prompts so each role starts from the same Testing-Agents knowledge anchor.
