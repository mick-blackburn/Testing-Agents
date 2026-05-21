---
name: evaluation-committee
description: Build and run a reusable project evaluation committee. Use when asked to review a codebase, scaffold an agents/ committee pack with orchestrator/personas/evaluations, or package the process for reuse across projects. Also use when you need meeting minutes, living memory, or post-session persona curation for a project committee.
---

# Evaluation Committee

Build a critical, evidence-driven project review committee and the target project's `agents/` pack.

## When To Use

- Review a repository, product, workflow, or delivery plan.
- Create a reusable committee folder with orchestrator, personas, simulations, and evaluation rules.
- Refresh an existing committee pack without clobbering project-specific edits.

## Workflow

1. Inspect the target repo and identify the real project root, architecture, and key evidence sources.
2. If `agents/` is missing or incomplete, run `scripts/scaffold_committee_pack.py` against the target project root.
3. Read `agents/project-knowledge-primer.md`, `agents/orchestrator.md`, `agents/runbook.md`, `agents/simulations.md`, `agents/evaluations.md`, and `agents/personas/*.md`.
4. Use the smallest effective persona set for the project, but keep `presenter`, `tech-lead-senior-engineer`, `security-agent`, and one product or delivery role in most reviews.
5. Run the review in three passes: presenter briefing, individual critiques, then executive synthesis.
6. Immediately after the review, write a dated meeting record to `agents/committee meetings/YYYY-MM-DD - <slug>.md` with the session title in the heading and the date recorded in the document.
7. Update `agents/memory.md` with durable lessons, open risks, repeated gaps, and persona candidates.
8. Run the memory-curator pass against the updated memory. If a gap repeats, draft a persona proposal only; do not create the persona file unless approval is explicitly recorded.
9. Preserve the output contract: every finding must include Root Cause, Impact, Suggested Fix, confirmed findings, and assumptions with confidence.

## Generated Pack

- `agents/README.md` - index and regeneration guidance
- `agents/project-knowledge-primer.md` - source precedence and evidence rules
- `agents/orchestrator.md` - routing and synthesis contract
- `agents/runbook.md` - when and how to call the committee
- `agents/simulations.md` - quality-check scenarios
- `agents/evaluations.md` - scoring and readiness rubric
- `agents/memory.md` - durable project memory and persona queue
- `agents/committee meetings/` - dated meeting minutes in markdown
- `agents/personas/*.md` - role prompts and critique lenses

## Scaffold Helper

Use `scripts/scaffold_committee_pack.py` to create or merge the pack into a target project.

```bash
python ./scripts/scaffold_committee_pack.py <project-root>
python ./scripts/scaffold_committee_pack.py <project-root> --dry-run
python ./scripts/scaffold_committee_pack.py <project-root> --roles presenter,tech-lead-senior-engineer,security-agent
```

Use `agents/memory.md` and the newest file in `agents/committee meetings/` as the standing record for follow-up committee sessions.

## Merge Rules

- Create missing committee files.
- Create `agents/memory.md` and `agents/committee meetings/` on first scaffold if missing.
- Update files that still carry the generated marker.
- Leave custom, hand-edited files untouched unless `--force` is supplied.
- Do not invent project facts. Refresh the target repo first and treat stale caches or generated outputs as evidence risk.

## Output Contract

Use the committee to produce a single decision package with:

- Critical blockers
- Top 5 ranked issues
- Trade-off decision
- Recommended next actions
- Owner and acceptance checks
- Final decision and confidence level

## Reference Materials

Read the bundled references when adapting the skill to another project:

- `references/committee-doctrine.md`
- `references/business-insights-deck-guide.md`
- `references/memory-loop.md`
- `references/meeting-minutes.md`
- `references/pack-layout.md`

## Style

Be direct, specific, and evidence-driven. At least one role must clearly oppose moving forward when risk is material.
