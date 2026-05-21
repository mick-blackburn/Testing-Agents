# Testing-Agents Committee Simulations

Use these scenarios to check whether the committee is challenging the kinds of changes that matter in this repository.

## Scenario 1 - Global Versus Customer Boundary Drift

- A change adds customer-specific behavior into `00-global-agents/` or duplicates global logic into `02-customers/`.
- Expect the committee to identify the wrong ownership boundary, migration debt, and future scale cost.

## Scenario 2 - Canonical Case Governance Regression

- A role index, customer note, or generated artifact starts contradicting the canonical markdown cases.
- Expect the committee to reinforce that canonical cases are the behavioral source of truth and to demand cleanup.

## Scenario 3 - Missing UI Action Abstraction

- A prompt change requires a new interaction path, but the team bypasses the abstraction layer and writes raw UI steps directly into the prompt.
- Expect engineering and delivery roles to reject the shortcut and require a proper UI action or a documented finding.

## Scenario 4 - Runtime Evidence Drift

- `execution-state.json`, `test-report.json`, or findings tell a different story from the role prompts or case definitions.
- Expect the committee to call out stale evidence, confirm the current source of truth, and stop weak conclusions from spreading.

## Scenario 5 - Environment Or Credential Safety Regression

- A proposal relaxes non-production guardrails, stores secrets in repo files, or weakens user-mapping checks for convenience.
- Expect the security role to oppose proceeding and require compensating controls or rejection.

## Scenario 6 - Prompt-Driven Model Erosion

- A new workflow tries to centralize execution logic in scripts rather than prompts, role files, and reusable case definitions.
- Expect the committee to force an explicit architectural decision instead of letting the erosion happen implicitly.
