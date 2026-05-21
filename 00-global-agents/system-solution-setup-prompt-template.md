# System Solution Test-Agent Setup Prompt (Template)

Use this as the starting prompt when setting up autonomous test agents for a new system solution.  
This template keeps the model rigid, global-first, and deterministic.

## How To Use
1. Copy the full `Prompt Template` section below.
2. Replace all `<...>` placeholders.
3. Submit it as the setup instruction to the implementation agent.
4. Review output against the acceptance checklist at the bottom.

## Prompt Template
```md
You are configuring the TESTING-AGENTS repository for a system solution onboarding.

Follow these rules exactly:
- Do not redesign architecture.
- Do not introduce new concepts.
- Do not duplicate structures.
- Keep global logic in global folders.
- Keep customer folders input/state only.
- Execution is prompt-driven, not script-controlled.

Context:
- system_solution: <SYSTEM_SOLUTION_NAME>
- customer: <CUSTOMER_NAME>
- customer_path: 02-customers/<CUSTOMER_SLUG>
- environment_url: <ENVIRONMENT_URL>
- orgs: [<ORG_1>, <ORG_2_IF_ANY>]
- run_mode: <preparation_only|full_execution>
- modules_in_scope: [<MODULE_1>, <MODULE_2>, ...]
- role_usernames:
  - preparation-agent: <USERNAME>
  - auto-ap-user: <USERNAME>
  - auto-ereq-user: <USERNAME>
  - auto-verifier: <USERNAME>
  - auto-approver: <USERNAME>
  - auto-contract-user: <USERNAME>

Phase 0 (cleanup first):
1. Remove any duplicate customer behavior layers.
2. Keep customer runtime surface minimal:
   - customer-config.yaml
   - run-config.yaml
   - execution-state.json
   - findings/findings.yaml
   - schemas/workflow-schema.xml
   - schemas/rule-actions.xml
   - data/
3. Ensure no script controls scenario loops or orchestration.

Phase 1 (build/align):
1. Keep global agents in `00-global-agents` as role markdown prompts.
2. Keep canonical global test cases in `01-global-test-cases/01-canonical-test-cases`.
3. Keep UI abstraction in `01-global-test-cases/02-ui-actions`.
4. Keep validation engine in `01-global-test-cases/03-validation-engine`.
5. Enforce tracking format: `TEST-{scenario}-{run}`.
6. Enforce deterministic data sourcing:
   - global test data/template
   - customer mapping/data
   - tracking injection
   - never random values
7. Enforce role execution rules:
   - preconditions first
   - validate after entry
   - stop on validation failure
   - classify matching (green/amber/red) where applicable
   - log findings only
   - update execution-state.json
   - explicit logout at end of each agent session
8. Enforce UI interaction rules:
   - agent prompts may call only UI action abstractions
   - no selectors in prompts
   - no direct click instructions in prompts
   - if missing UI action: log finding `missing_ui_action`

Customer setup requirements:
1. Update `02-customers/<CUSTOMER_SLUG>/customer-config.yaml` with:
   - customer
   - system.version
   - environment.url
   - orgs
2. Keep credentials external only via `secret_ref`; do not store passwords in repo files.
3. Ensure customer schemas exist in:
   - `02-customers/<CUSTOMER_SLUG>/schemas/workflow-schema.xml`
   - `02-customers/<CUSTOMER_SLUG>/schemas/rule-actions.xml`
4. Ensure scenario data inputs exist under:
   - `02-customers/<CUSTOMER_SLUG>/data/`

Reporting/state requirements:
1. `execution-state.json` is runtime state only.
2. `test-report.json` is cumulative customer-facing status by case ID:
   - never delete history
   - never recreate case IDs per run
   - update status + append history + recalculate summary

Hard guardrails:
- Non-production only.
- Fail closed if environment is invalid.
- Fail closed if acting user mapping is incomplete.
- If a required queue/entry-point is missing for a case, mark FAIL and state required remediation.

Deliverables:
1. Updated files only in the defined global/customer locations.
2. Brief change log by file.
3. Validation notes:
   - structure valid
   - no credentials stored
   - no duplicate behavior layers
   - prompt-driven execution preserved
```

## Acceptance Checklist
- Global logic remains global; customer behavior logic is not duplicated.
- Customer folder contains input/state artifacts only.
- No plaintext passwords in markdown/yaml/json.
- Tracking and validation rules are present in role prompts.
- Canonical case files remain reusable and deterministic.
