# Committee Meeting: Testing-Agents Committee Pack Implementation

Date: 2026-04-17

## Attendees / Personas

- presenter
- tech-lead-senior-engineer
- security-agent
- delivery-manager
- memory-curator

## Decision Question

- How should the reusable evaluation-committee skill be implemented for the `Testing-Agents` repository so it is immediately usable and safe to refresh later?

## Evidence Reviewed

- `00-readme.md`
- root `memory.md`
- `00-global-agents/README.md`
- `00-global-agents/system-solution-setup-prompt-template.md`
- `01-global-test-cases/01-canonical-test-cases/`
- `02-customers/softcoops/`
- `evaluation-committee/SKILL.md`
- `evaluation-committee/scripts/scaffold_committee_pack.py`

## Findings

### Confirmed Findings

- Severity: Medium
  Root Cause: The repo had the reusable evaluation-committee bundle checked in under `evaluation-committee/`, but no active root `agents/` pack for this project.
  Impact: The skill existed as reference material rather than an operational committee workflow for repository decisions.
  Suggested Fix: Scaffold a root `agents/` pack and tailor the high-value docs to the Testing-Agents architecture.

- Severity: Medium
  Root Cause: The generic scaffold content does not mention the repo's prompt-driven model, global-versus-customer boundary, or canonical case governance.
  Impact: A committee could give advice that fits a generic software project but conflicts with this repository's actual operating rules.
  Suggested Fix: Customize the primer, orchestrator, runbook, simulations, and committee memory for this project.

- Severity: Low
  Root Cause: Generated-marker files are designed to be overwritten on refresh.
  Impact: Tailored project guidance could be lost if customized files continue to look generated.
  Suggested Fix: Remove the generated marker from the project-specific committee docs that are intentionally hand-tailored.

### Assumptions

- Assumption: Medium confidence
  Root Cause: Only one customer pack with strong runtime evidence is currently visible.
  Impact: Some committee guidance is anchored mainly on SoftCoOps until more customer packs mature.
  Suggested Fix: Revisit the committee memory and persona mix when more active customers are added.

## Decisions

- Proceed with a root `agents/` committee pack generated from the scaffold helper.
- Keep generic persona files generated, but hand-tailor the core project guidance files.
- Treat root `memory.md` as the authoritative operational memory and `agents/memory.md` as the committee synthesis layer.

## Open Questions

- When a customer-specific discovery repeats, what is the exact promotion threshold for making it a global rule?
- Does the repo need a single architecture map document, or should that remain distributed across existing docs?

## Follow-Ups

- Use this pack for the next architecture, prompt-governance, or customer-boundary review.
- Update `agents/memory.md` after each committee session.
- Add persona proposals only after the same gap appears in multiple reviews.

## Memory Delta

- Added durable committee guidance for the repo's prompt-driven model and evidence precedence.
- Recorded two initial recurring gaps around architecture mapping and promotion criteria.
- Established the first committee meeting record and root-versus-committee memory split.
