# TESTING-AGENTS Repository

## Objective
Prompt-driven autonomous process testing.

System model:

- Global: logic, behavior, orchestration
- Customer: input and runtime state only
- Execution: prompt-driven
- Orchestrator: control layer
- Agents: execution engine

## Global Structure
- `00-global-agents/`
  - `01-role-library/`
  - `02-stage-orchestration/`
  - `03-shared-prompts/`
    - `orchestrator-prompt.md`
    - `run-prompt.md`
- `01-global-test-definitions/`
  - `test-data/`
  - `tasks/`
  - `matching/`
  - `system-jobs/`
  - `system-variants/`
- `01-standard-system/`
  - `03-output-template/`
  - `06-scenario-overlays/`
  - `08-scenarios/`
- `03-validation-engine/`
- `03-ui-actions/`
- `scripts/promote_findings.py`

## Customer Structure
Each customer folder must contain:

- `customer-config.yaml`
- `run-config.yaml`
- `execution-state.json`
- `findings/findings.yaml`
- `schemas/workflow-schema.xml`
- `schemas/rule-actions.xml`
- `data/`
- `customer-mapping.yaml` (optional)

## Execution Entry
Execution starts from prompts:

1. `00-global-agents/03-shared-prompts/run-prompt.md`
2. `00-global-agents/03-shared-prompts/orchestrator-prompt.md`
3. `preparation-agent`
4. scenario execution by selected role agents

Script-based execution control is not used.

## Setup Prompt Template
For new system-solution onboarding, start from:

- `00-global-agents/system-solution-setup-prompt-template.md`

This is the canonical copy/paste setup prompt for configuring test agents with global logic and customer input/state separation.
