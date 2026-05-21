# Testing-Agents Committee Memory

This file is the committee-level counterpart to the root `memory.md`.
Use it for durable review guidance, recurring gaps, and committee history rather than copying the full operational memory ledger.

## Stable Guidance

- The repository is for non-production prompt-driven process testing.
- Global behavior belongs in `00-global-agents/` and `01-global-test-cases/`; customer packs under `02-customers/` should remain focused on input, schemas, runtime state, and findings.
- Canonical markdown cases in `01-global-test-cases/01-canonical-test-cases/` are the behavioral source of truth.
- Role prompts should use reusable UI abstractions instead of raw selectors or direct click instructions.
- Root `memory.md` remains the authoritative operational memory for confirmed repository rules; this file stores committee-specific synthesis and review follow-through.
- `02-customers/softcoops/` is currently the strongest real evidence base for customer-specific review questions.
- Path references in prompts, READMEs, and onboarding docs must match the live filesystem; stale structure references are committee-level blockers because they undermine deterministic execution.
- The repository should have one authoritative customer credential and role-mapping contract; competing filenames for the same concept should be treated as architecture drift, not harmless naming variance.
- A scenario should not remain the default `full_execution` path if current evidence shows it cannot complete under the supported UI-action and execution-environment constraints.

## Session Log

- `2026-04-17 - committee-pack-implementation.md` - Decision question: how should the evaluation-committee skill be implemented for this repository? Verdict: proceed with a tailored root `agents/` pack anchored to repo structure and existing memory.
- `2026-04-17 - first-project-review.md` - Decision question: is the current project structure ready for reliable prompt-driven expansion and broader execution? Verdict: the repository foundation is promising, but it is not ready to broaden `full_execution` until path-contract drift and the blocked AP Non-PO path are corrected.

## Recurring Gaps

- `GAP-001` - Repo-wide architecture map linking prompts, canonical cases, UI actions, validation rules, and customer runtime artifacts in one place. Cycle count: 2.
- `GAP-002` - Clear criteria for when customer-specific discoveries should be promoted from local evidence into global standards. Cycle count: 2.
- `GAP-003` - Path and naming contract drift across README files, prompts, and customer credential sources. Cycle count: 1.
- `GAP-004` - Primary AP Non-PO execution path is still blocked by an intentionally unimplemented UI action plus execution-environment upload limits. Cycle count: 1.

## Persona Candidates

- Proposal only: `repository-architect.md`
  Mission: Keep repo structure maps, file-path references, and ownership boundaries aligned across prompts, READMEs, and customer-pack contracts.
  Reason: `GAP-001` repeated across two committee sessions, and the current persona set can identify the drift but does not explicitly own architecture-map maintenance.

## Approved Persona Changes

- 2026-04-17: Existing persona prompts under `agents/personas/` were explicitly updated with Testing-Agents knowledge anchors by user request.

## Open Questions

- When should scaffold-only scenarios such as offline or email-driven flows move into active runtime scope?
- What additional committee roles, if any, are needed once more customers beyond SoftCoOps are active?
- Should the project add a dedicated architecture map, or is the existing split across `00-readme.md`, root `memory.md`, and folder structure sufficient?
- Should `agent-account-setup.yaml` become the explicit repository-wide replacement for `customer-mapping.yaml`, or should the older name be restored for consistency?
