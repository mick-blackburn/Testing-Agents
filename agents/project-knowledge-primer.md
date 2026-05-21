# Testing-Agents Knowledge Primer

This primer is the mandatory baseline for committee reviews in `C:\Git\Testing-Agents`.
The project is a prompt-driven autonomous process-testing repository, not a general web app or a conventional code-first automation service.

## Confirmed Project Model

- The repository's stated objective is prompt-driven autonomous process testing.
- Global logic, role behavior, and orchestration live in `00-global-agents/` and `01-global-test-cases/`.
- Customer folders under `02-customers/` should contain customer input, runtime state, schemas, data, and findings rather than duplicated global behavior.
- Execution is intentionally prompt-driven; script-based execution control is not the governing model.
- The current concrete customer pack with the richest evidence is `02-customers/softcoops/`.

## Mandatory Source Precedence

- Current repository files and structure, especially `00-readme.md`, `memory.md`, `00-global-agents/`, `01-global-test-cases/`, and the active customer pack
- Runtime and state artifacts such as `execution-state.json`, `test-report.json`, findings, schemas, and customer config files
- Setup and onboarding guidance such as `00-global-agents/system-solution-setup-prompt-template.md`
- Local helper scripts in `99-scripts/` when they summarize or transform evidence rather than define behavior
- Legacy notes and ignored scenario files only when higher-priority sources cannot answer the question

## Terminology Mapping

- "Global agents" means reusable role prompts and orchestration guidance in `00-global-agents/`.
- "Canonical test cases" means the reusable markdown cases in `01-global-test-cases/01-canonical-test-cases/`; these are the behavioral source of truth.
- "UI actions" means the abstraction layer in `01-global-test-cases/02-ui-actions/`; prompts should depend on these abstractions rather than raw selectors.
- "Validation engine" means the reusable checks in `01-global-test-cases/03-validation-engine/`.
- "Customer pack" means a folder under `02-customers/<customer>/` containing customer-specific input, schemas, runtime state, and reports.
- "Repository memory" means the root `memory.md`, which is the authoritative operational memory for confirmed cross-session rules.

## Required Discipline

- Separate confirmed findings from assumptions and give every assumption a confidence level.
- For each issue, include Root Cause, Impact, and Suggested Fix.
- Treat generated files, cached outputs, stale reports, and screenshots as evidence risks until cross-checked against current source files and runtime state.
- Do not recommend moving customer-specific behavior into customer folders if the repository model says that behavior belongs in global prompts or cases.
- Do not recommend adding script orchestration that weakens the prompt-driven execution model without explicitly calling out the architectural trade-off.

## Review Anchors

- Start from `00-readme.md` and root `memory.md` before debating architectural changes.
- Verify any behavior claim against the relevant role prompt, canonical case, UI action abstraction, or customer runtime artifact.
- Check whether a proposed fix preserves the global-versus-customer boundary before treating it as valid.
- When a finding depends on live-customer behavior, prefer evidence from `02-customers/softcoops/` over generic assumptions.
