# Evaluation Committee Pack Layout

## Generated Tree

```text
agents/
  README.md
  memory.md
  committee meetings/
    README.md
  orchestrator.md
  runbook.md
  simulations.md
  evaluations.md
  project-knowledge-primer.md
  personas/
    presenter.md
    ceo.md
    coo.md
    cfo-finance-lead.md
    product-manager.md
    tech-lead-senior-engineer.md
    ai-expert.md
    devops-engineer.md
    security-agent.md
    designer.md
    sales-representative.md
    customer-success-manager.md
    customer-representative.md
    delivery-manager.md
    principal-consultant-data-quality.md
    memory-curator.md
```

## File Roles

- `README.md` - quick index and regeneration notes
- `memory.md` - living project memory that grows with each committee session
- `committee meetings/` - dated session records and meeting minutes
- `project-knowledge-primer.md` - shared evidence baseline and source precedence
- `orchestrator.md` - how to route analysis and synthesize the final decision
- `runbook.md` - when to invoke the committee and what inputs to gather
- `simulations.md` - scenario prompts that test committee quality
- `evaluations.md` - scoring, readiness, and final report contract
- `personas/*.md` - role-specific critique lenses

## Regeneration Rules

- Add the generated marker to every file the scaffold helper writes.
- Overwrite only files that still carry the generated marker unless `--force` is requested.
- Preserve hand-edited customizations in the target project by default.
- Prune any persona files that do not fit the target project; regenerate only the ones still needed.

## Default Persona Set

The scaffold starts with the current committee pattern:

- Presenter
- CEO
- COO
- CFO / Finance Lead
- Product Manager
- Tech Lead / Senior Engineer
- AI Expert
- DevOps Engineer
- Security Agent
- Designer
- Sales Representative
- Customer Success Manager
- Customer Representative
- Delivery Manager
- Principal Consultant
- Memory Curator

## Memory Loop

The memory-curator persona reviews the latest minutes and memory file after each session.

- Update durable guidance and repeated gaps.
- Propose new personas only when the same gap recurs.
- Record the proposal in memory first.
- Wait for explicit approval before writing a new persona file.

Use the subset that best matches the target project. Smaller projects should keep only the roles that materially change the decision.
