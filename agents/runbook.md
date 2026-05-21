# Testing-Agents Committee Runbook

Use this runbook when a proposed change could alter repository boundaries, execution discipline, or customer delivery safety.

## When To Call The Committee

- A change touches both `00-global-agents/` and `02-customers/` and the correct ownership boundary is unclear.
- A proposal changes canonical case structure, stage orchestration, UI action abstractions, or validation rules.
- A customer-specific discovery needs to be promoted into a global rule.
- A workaround introduces script orchestration or direct UI instructions into a prompt-driven area.
- Access, credential, environment, or audit-trace handling is changing.
- We need to judge whether a scenario should remain scaffold-only or become active runtime scope.

## Minimum Inputs

- Decision question
- Impacted paths
- Current-state summary with confirmed evidence
- Constraints such as customer urgency, risk tolerance, and delivery effort
- At least one real alternative when a trade-off exists

## Standard Review Flow

- Presenter briefing grounded in current repo files
- Individual critiques from the smallest effective persona set
- Challenge round focused on blockers and unstated trade-offs
- Executive synthesis and final recommendation
- Minutes written to `committee meetings/YYYY-MM-DD - <slug>.md`
- `agents/memory.md` updated with durable lessons and repeated gaps
- `memory-curator` pass recorded after the memory update

## Testing-Agents-Specific Evidence Checklist

- `00-readme.md` and root `memory.md` were reviewed first
- Impacted role prompts, canonical cases, or customer artifacts were read directly
- Customer-specific evidence was not generalized without support
- Generated or cached artifacts were cross-checked against current source files
- Any assumption about environment, credentials, or queue access was labeled with confidence

## Safe Refresh Rules

- Regenerate only files that still carry the evaluation-committee generated marker.
- Preserve project-tailored committee docs unless a deliberate replacement is approved.
- Treat the scaffold helper as a starting point, not the final project-specific wording.

## Output Artifact

- Produce one markdown decision package with blockers, ranked issues, trade-offs, next actions, owners, acceptance checks, and final confidence.

## Success Criteria

- The review protects the repository's prompt-driven operating model unless a conscious change is recommended.
- The final output identifies the real boundary owner for each major fix.
- The meeting record and committee memory are updated in the same session.
