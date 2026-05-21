# Testing-Agents Committee Pack

This folder adapts the reusable evaluation-committee skill to the `Testing-Agents` repository.
Use it when we need a critical review of prompt architecture, customer-pack boundaries, runtime evidence rules, or delivery trade-offs before changing the system.

## Core Files

- `project-knowledge-primer.md` anchors the committee in this repo's actual structure and evidence rules.
- `orchestrator.md` defines how to route the right personas and what the final decision package must contain.
- `runbook.md` explains when to call the committee for this project and what inputs to gather first.
- `simulations.md` stress-tests the committee against the failure modes that matter most here.
- `evaluations.md` keeps the output contract and scoring consistent.
- `memory.md` stores committee-level lessons, recurring gaps, and approved persona changes.
- `committee meetings/` stores one dated markdown record per session.
- `personas/` contains the reusable critique lenses generated from the skill pack.

## How To Refresh

- Regenerate the generic pack with `python .\evaluation-committee\scripts\scaffold_committee_pack.py .`
- Project-tailored files in this folder no longer carry the generated marker and should be reviewed manually before replacement.
- Persona files and untouched generated files can still be refreshed safely by rerunning the scaffold helper.

## Default Persona Set For This Repo

- Keep `presenter`, `tech-lead-senior-engineer`, `security-agent`, and `delivery-manager` in most sessions.
- Add `principal-consultant-data-quality` when schema fidelity, evidence quality, or customer mapping is in question.
- Add `product-manager` or `customer-representative` when a change affects scenario clarity or user workflow realism.
- Add `ai-expert` when prompt design, agent routing, or model behavior is materially changing.
