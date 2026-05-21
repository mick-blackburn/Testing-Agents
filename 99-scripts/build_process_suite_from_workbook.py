"""Build end-to-end process suite tables from SIT Test Scripts workbook.

Outputs:
- Global role-based process suite CSV (usernames are placeholders).
- Customer-bound process suite CSV (usernames resolved from customer-mapping.yaml when possible).

This script is deterministic: it reads workbook rows as tasks and orders them by
sheet name + Test Ref.
"""

from __future__ import annotations

import csv
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from openpyxl import load_workbook


WORKBOOK_PATH = "SIT Test Scripts - Standard.xlsm"
SCENARIOS_PATH = Path("01-standard-system/08-scenarios/scenarios.yaml")


MODULE_SHEETS: list[str] = [
    "Administration",
    "eReq",
    "Orders",
    "Capture",
    "AP Automation",
    "Pre Approved Spend",
    "Contract Management",
    "ERP Invoice Integration",
    "Other Bespoke Tests",
]


SHEET_TO_MODULE: dict[str, str] = {
    "Administration": "administration",
    "eReq": "ereq",
    "Orders": "orders",
    "Capture": "capture",
    "AP Automation": "ap-automation",
    "Pre Approved Spend": "pre-approved-spend",
    "Contract Management": "contract-management",
    "ERP Invoice Integration": "erp-invoice-integration",
    "Other Bespoke Tests": "other-bespoke-tests",
}


ROLE_TO_GLOBAL_AGENT: dict[str, str] = {
    "AP Processor": "ap-processor",
    "Approver": "approver",
    "Buyer": "buyer",
    "Capture Analyst": "capture-analyst",
    "Contract Manager": "contract-manager",
    "Delivery Consultant": "delivery-consultant",
    "Integration Admin": "integration-admin",
    "Preparation Agent": "preparation-agent",
    "Query Responder": "query-responder",
    "Receiver": "receiver",
    "Requisitioner": "requisitioner",
    "Support Monitor": "support-monitor",
    "Verifier": "verifier",
}


@dataclass(frozen=True)
class WorkbookTask:
    sheet: str
    module: str
    test_ref: str
    test_step: str
    expected_outcome: str
    legacy_row: int


@dataclass(frozen=True)
class ScenarioDef:
    scenario_id: str
    name: str
    module: str
    status: str
    primary_role: str
    supporting_roles: list[str]
    legacy_ref: str


def _safe_str(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _load_scenarios(path: Path) -> list[ScenarioDef]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    items = (data or {}).get("scenarios") if isinstance(data, dict) else None
    out: list[ScenarioDef] = []
    if not isinstance(items, list):
        return out
    for item in items:
        if not isinstance(item, dict):
            continue
        agents = item.get("agents") or {}
        primary = ""
        supporting: list[str] = []
        if isinstance(agents, dict):
            primary = _safe_str(agents.get("primary"))
            supporting_raw = agents.get("supporting") or []
            if isinstance(supporting_raw, list):
                supporting = [_safe_str(x) for x in supporting_raw if _safe_str(x)]
        data_section = item.get("data") or {}
        legacy_ref = ""
        if isinstance(data_section, dict):
            legacy_ref = _safe_str(data_section.get("legacy_ref"))
        out.append(
            ScenarioDef(
                scenario_id=_safe_str(item.get("id")),
                name=_safe_str(item.get("name")),
                module=_safe_str(item.get("module")),
                status=_safe_str(item.get("status")),
                primary_role=primary,
                supporting_roles=supporting,
                legacy_ref=legacy_ref,
            )
        )
    return [s for s in out if s.scenario_id and s.module and s.legacy_ref]


def _scenario_lookup(scenarios: list[ScenarioDef]) -> dict[tuple[str, str], ScenarioDef]:
    # (module, legacy_ref) -> scenario
    lookup: dict[tuple[str, str], ScenarioDef] = {}
    for s in scenarios:
        lookup[(s.module, s.legacy_ref)] = s
    return lookup


def _load_tasks_from_workbook(path: str) -> list[WorkbookTask]:
    wb = load_workbook(path, data_only=True, read_only=True, keep_vba=True)
    tasks: list[WorkbookTask] = []
    for sheet in MODULE_SHEETS:
        ws = wb[sheet]
        module = SHEET_TO_MODULE.get(sheet, "")
        # Header row is 5 in this workbook shape.
        empty_streak = 0
        for r in range(6, 5000):
            test_ref = _safe_str(ws.cell(r, 1).value)
            test_step = _safe_str(ws.cell(r, 2).value)
            expected = _safe_str(ws.cell(r, 3).value)
            if not test_ref and not test_step and not expected:
                empty_streak += 1
                # Stop once we've passed the table (prevents slow scanning).
                if empty_streak >= 30:
                    break
                continue
            empty_streak = 0
            if not test_ref:
                continue
            tasks.append(
                WorkbookTask(
                    sheet=sheet,
                    module=module,
                    test_ref=test_ref,
                    test_step=test_step,
                    expected_outcome=expected,
                    legacy_row=r,
                )
            )
    return tasks


def _load_customer_username_map(customer_mapping_path: Path) -> dict[str, str]:
    """Map global_agent -> customer alias (username reference)."""
    if not customer_mapping_path.exists():
        return {}
    data = yaml.safe_load(customer_mapping_path.read_text(encoding="utf-8"))
    users = (data or {}).get("users") if isinstance(data, dict) else None
    if not isinstance(users, list):
        return {}
    mapping: dict[str, str] = {}
    for u in users:
        if not isinstance(u, dict):
            continue
        global_agent = _safe_str(u.get("global_agent"))
        alias = _safe_str(u.get("alias")) or _safe_str(u.get("username"))
        if global_agent and alias and global_agent not in mapping:
            mapping[global_agent] = alias
    return mapping


def _write_csv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k, "") for k in fieldnames})


def build_rows(
    tasks: list[WorkbookTask],
    scenario_by_module_ref: dict[tuple[str, str], ScenarioDef],
    username_by_agent: dict[str, str] | None,
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for t in tasks:
        scenario = scenario_by_module_ref.get((t.module, t.test_ref))
        scenario_id = scenario.scenario_id if scenario else ""
        primary_role = scenario.primary_role if scenario else ""
        supporting_roles = ", ".join(scenario.supporting_roles) if scenario else ""
        primary_agent = ROLE_TO_GLOBAL_AGENT.get(primary_role, "")
        username = ""
        if username_by_agent is not None:
            if primary_agent:
                username = username_by_agent.get(primary_agent, f"UNMAPPED:{primary_agent}")
        else:
            if primary_agent:
                username = f"{{{{alias_for_agent:{primary_agent}}}}}"

        rows.append(
            {
                "process_id": t.module,
                "process_name": t.sheet,
                "step_seq": t.test_ref,
                "scenario_id": scenario_id,
                "workbook_test_ref": t.test_ref,
                "workbook_row": str(t.legacy_row),
                "task_name": t.test_step,
                "agent_role_primary": primary_role,
                "agent_roles_supporting": supporting_roles,
                "username": username,
                "action_description": t.expected_outcome,
                "pass_fail": "",
                "next_steps": "",
                "case_id": "",
            }
        )
    return rows


def main(argv: list[str]) -> int:
    repo_root = Path(".")
    scenarios = _load_scenarios(SCENARIOS_PATH)
    lookup = _scenario_lookup(scenarios)
    tasks = _load_tasks_from_workbook(WORKBOOK_PATH)

    # Global suite (placeholder usernames)
    global_rows = build_rows(tasks, lookup, username_by_agent=None)
    fields = [
        "process_id",
        "process_name",
        "step_seq",
        "scenario_id",
        "workbook_test_ref",
        "workbook_row",
        "task_name",
        "agent_role_primary",
        "agent_roles_supporting",
        "username",
        "action_description",
        "pass_fail",
        "next_steps",
        "case_id",
    ]
    _write_csv(repo_root / "01-standard-system/08-scenarios/process-suite.global.csv", global_rows, fields)

    # Customer bound suite (SoftCoOps by default)
    customer = "softcoops"
    if len(argv) >= 2 and argv[1].strip():
        customer = argv[1].strip()
    customer_map = _load_customer_username_map(repo_root / "02-customers" / customer / "customer-mapping.yaml")
    customer_rows = build_rows(tasks, lookup, username_by_agent=customer_map)
    _write_csv(repo_root / "02-customers" / customer / "process-suite.customer.csv", customer_rows, fields)

    print("Wrote:")
    print(" - 01-standard-system/08-scenarios/process-suite.global.csv")
    print(f" - 02-customers/{customer}/process-suite.customer.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
