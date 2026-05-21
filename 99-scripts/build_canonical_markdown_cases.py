"""Generate canonical global markdown test cases and role indexes.

Inputs:
- 01-global-test-cases/scenarios.yaml
- 01-global-test-cases/process-suite.global.csv

Outputs:
- 01-global-test-cases/canonical-cases/README.md
- 01-global-test-cases/canonical-cases/cases/<scenario_id - name>.md
- 01-global-test-cases/canonical-cases/role-index/<role>.md
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(".")
SCENARIOS_FILE = ROOT / "01-global-test-cases/scenarios.yaml"
PROCESS_SUITE_FILE = ROOT / "01-global-test-cases/process-suite.global.csv"
OUT_ROOT = ROOT / "01-global-test-cases/canonical-cases"
CASE_DIR = OUT_ROOT / "cases"
ROLE_DIR = OUT_ROOT / "role-index"


DOC_SOURCE = "SoftCo10 2023 System Integration Tests.docx"


MODULE_TO_DOC_SECTION = {
    "administration": "2.1 Inbound Integration",
    "capture": "2.2 Invoice Capture and Automation",
    "ap-automation": "2.2 Invoice Capture and Automation",
    "ereq": "2.3 eProcurement",
    "orders": "2.3 eProcurement",
    "pre-approved-spend": "2.3 eProcurement",
    "contract-management": "2.4 Contract Management & Matching",
    "erp-invoice-integration": "2.5 Outbound Integration",
    "other-bespoke-tests": "3.3 Outstanding Items",
}


@dataclass(frozen=True)
class Scenario:
    scenario_id: str
    name: str
    module: str
    status: str
    primary_role: str
    supporting_roles: list[str]
    legacy_ref: str


@dataclass(frozen=True)
class ProcessRow:
    scenario_id: str
    task_name: str
    action_description: str
    workbook_row: str


def _s(v: Any) -> str:
    return "" if v is None else str(v).strip()


def load_scenarios(path: Path) -> list[Scenario]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    rows = (data or {}).get("scenarios", [])
    out: list[Scenario] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        agents = row.get("agents", {})
        data_block = row.get("data", {})
        primary = _s(agents.get("primary")) if isinstance(agents, dict) else ""
        supporting = agents.get("supporting", []) if isinstance(agents, dict) else []
        out.append(
            Scenario(
                scenario_id=_s(row.get("id")),
                name=_s(row.get("name")),
                module=_s(row.get("module")),
                status=_s(row.get("status")),
                primary_role=primary,
                supporting_roles=[_s(x) for x in supporting if _s(x)],
                legacy_ref=_s(data_block.get("legacy_ref")) if isinstance(data_block, dict) else "",
            )
        )
    return [x for x in out if x.scenario_id]


def load_process_rows(path: Path) -> dict[str, ProcessRow]:
    out: dict[str, ProcessRow] = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = _s(row.get("scenario_id"))
            if not sid or sid in out:
                continue
            out[sid] = ProcessRow(
                scenario_id=sid,
                task_name=_s(row.get("task_name")),
                action_description=_s(row.get("action_description")),
                workbook_row=_s(row.get("workbook_row")),
            )
    return out


def _slug(role: str) -> str:
    return role.lower().replace(" ", "-").replace("/", "-")


def _safe_filename(text: str) -> str:
    safe = text.strip()
    for ch in '<>:"/\\|?*':
        safe = safe.replace(ch, " ")
    safe = " ".join(safe.split())
    return safe


def _case_filename(s: Scenario) -> str:
    return f"{_safe_filename(s.scenario_id)} - {_safe_filename(s.name)}.md"


def render_case_md(s: Scenario, p: ProcessRow | None) -> str:
    task_name = p.task_name if p else s.name
    action_desc = p.action_description if p else "Execute scenario action as defined."
    workbook_row = p.workbook_row if p else ""
    doc_section = MODULE_TO_DOC_SECTION.get(s.module, "Document section not mapped")
    support = ", ".join(s.supporting_roles) if s.supporting_roles else "None"
    handoff_to = s.supporting_roles[0] if s.supporting_roles else "None"
    status_note = "Executable" if s.status == "active" else f"Non-active ({s.status})"

    return f"""# {s.scenario_id} - {s.name}

## Canonical Metadata
- Case ID: `{s.scenario_id}`
- Module: `{s.module}`
- Scenario Status: `{status_note}`
- Legacy Ref: `{s.legacy_ref}`
- Source Workbook Row: `{workbook_row}`
- Source Document: `{DOC_SOURCE}`
- Source Document Section: `{doc_section}`

## Runtime Schema Abstraction Inputs
- Workflow schema: `02-customers/{{customer}}/schemas/workflow-schema.xml`
- Rule actions schema: `02-customers/{{customer}}/schemas/rule-actions.xml`
- Rule: use schema/rule values as abstraction inputs for routing, field validation, and expected status checks.

## Actor Model (Global Roles)
- Primary role: `{s.primary_role}`
- Supporting roles: `{support}`
- Expected first handoff target: `{handoff_to}`

## Preconditions
- Environment URL contains `-uat` or `-test`.
- Acting role has mapped username + secret reference at runtime.
- Tracking key format is `TEST-{{scenario}}-{{run}}`.
- Canonical step order must not be changed at runtime.

## Execution Steps
| Step ID | Actor Role | Username (Runtime) | Action Description | Expected Outcome | Pass/Fail | Next Steps | Case ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {s.scenario_id}-S01 | {s.primary_role} | `{{username_for_role}}` | Enter scenario through required queue/entry point for module `{s.module}`. | Entry gate is valid and case context is loaded. |  |  | {s.scenario_id} |
| {s.scenario_id}-S02 | {s.primary_role} | `{{username_for_role}}` | Execute task `{task_name}`. | Action is saved/applied with no blocking validation errors. |  |  | {s.scenario_id} |
| {s.scenario_id}-S03 | {s.primary_role} | `{{username_for_role}}` | Validate expected result using scenario data and schema abstraction references. | `{action_desc}` |  |  | {s.scenario_id} |
| {s.scenario_id}-S04 | {s.primary_role} | `{{username_for_role}}` | Record handoff state and transition ownership to next role if defined. | Handoff expected vs actual is explicit in output record. |  |  | {s.scenario_id} |

## Pass / Fail Rules
- PASS: all steps complete in order and expected outcomes are met.
- FAIL: any step cannot be completed as written, or expected outcome is not met.
- On FAIL, stop scenario immediately and record:
  - `failed_step`
  - `failure_reason`
  - `required_action`
  - `evidence_ref`

## Evidence Required
- Before and after owner/queue state.
- Tracking value and live case/transaction ID.
- Validation result and handoff expected vs actual.
"""


def render_readme(scenarios: list[Scenario]) -> str:
    lines = [
        "# Canonical Global Test Cases",
        "",
        "This folder is the single source of truth for test behavior.",
        "",
        "Rules:",
        "- Cases are global and canonical.",
        "- Role-index files reference these cases; they do not duplicate behavior.",
        "- Runtime can apply only non-behavioral overrides (for example queue alias or timeout).",
        "- If a step cannot run as written, case must fail and stop.",
        "",
        "## Cases",
    ]
    for s in scenarios:
        lines.append(f"- `{s.scenario_id}`: `{s.name}` (`{s.module}`)")
    return "\n".join(lines) + "\n"


def render_role_index(role: str, scenarios: list[Scenario]) -> str:
    lines = [
        f"# Role Index - {role}",
        "",
        "Canonical cases owned or supported by this role.",
        "",
        "Rules:",
        "- Follow canonical case file steps only.",
        "- Do not alter step order or expected outcomes.",
        "- On failure, stop and record remediation.",
        "",
        "## Case References",
    ]
    dedup = {s.scenario_id: s for s in scenarios}
    for sid in sorted(dedup):
        lines.append(f"- `{sid}` -> `../cases/{_case_filename(dedup[sid])}`")
    return "\n".join(lines) + "\n"


def main() -> int:
    scenarios = load_scenarios(SCENARIOS_FILE)
    process_map = load_process_rows(PROCESS_SUITE_FILE) if PROCESS_SUITE_FILE.exists() else {}

    CASE_DIR.mkdir(parents=True, exist_ok=True)
    ROLE_DIR.mkdir(parents=True, exist_ok=True)
    for old in CASE_DIR.glob("*.md"):
        old.unlink()
    for old in ROLE_DIR.glob("*.md"):
        old.unlink()

    role_to_cases: dict[str, list[Scenario]] = {}
    for s in scenarios:
        p = process_map.get(s.scenario_id)
        case_file = CASE_DIR / _case_filename(s)
        case_file.write_text(render_case_md(s, p), encoding="utf-8")
        if s.primary_role:
            role_to_cases.setdefault(s.primary_role, []).append(s)
        for role in s.supporting_roles:
            if role:
                role_to_cases.setdefault(role, []).append(s)

    (OUT_ROOT / "README.md").write_text(render_readme(scenarios), encoding="utf-8")

    for role, entries in sorted(role_to_cases.items()):
        role_file = ROLE_DIR / f"{_slug(role)}.md"
        role_file.write_text(render_role_index(role, entries), encoding="utf-8")

    print(f"Generated {len(scenarios)} canonical case markdown files.")
    print(f"Generated {len(role_to_cases)} role index files.")
    print(f"Output: {OUT_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
