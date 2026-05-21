"""Seed/sync a customer's test-report.json with all in-scope scenario IDs.

Goals:
- The customer-facing "test script" is a complete list of scenario IDs.
- Scenario entries are stable: each scenario ID has exactly one record that is
  updated over time (PASS/FAIL) with preserved history.
- This script does not execute scenarios or control flow.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - exercised in minimal runtimes
    yaml = None


@dataclass(frozen=True)
class ScenarioDef:
    scenario_id: str
    name: str
    module: str
    status: str


def _safe_str(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def _read_yaml(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        return yaml.safe_load(text)
    return _read_minimal_yaml(text)


def _read_minimal_yaml(text: str) -> dict[str, Any]:
    """Parse the small YAML subset used by run-config.yaml.

    This intentionally supports only top-level scalars, one nested mapping, and
    scalar lists. It keeps report sync independent of PyYAML in agent runtimes.
    """
    root: dict[str, Any] = {}
    current_top: str | None = None
    current_nested: str | None = None

    for raw_line in text.splitlines():
        if raw_line.lstrip().startswith("#"):
            continue
        line = raw_line.split("#", 1)[0].rstrip()
        if not line.strip():
            continue

        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()

        if indent == 0:
            current_nested = None
            if content.endswith(":"):
                current_top = content[:-1].strip()
                root[current_top] = {}
                continue
            if ":" in content:
                key, value = content.split(":", 1)
                current_top = key.strip()
                root[current_top] = _parse_scalar(value)
            continue

        if indent == 2 and current_top:
            parent = root.setdefault(current_top, {})
            if not isinstance(parent, dict):
                continue
            if content.endswith(":"):
                current_nested = content[:-1].strip()
                parent[current_nested] = []
                continue
            if ":" in content:
                key, value = content.split(":", 1)
                current_nested = key.strip()
                parent[current_nested] = _parse_scalar(value)
            continue

        if indent >= 4 and content.startswith("- ") and current_top and current_nested:
            parent = root.get(current_top)
            if not isinstance(parent, dict):
                continue
            values = parent.setdefault(current_nested, [])
            if isinstance(values, list):
                values.append(_parse_scalar(content[2:]))

    return root


def _parse_scalar(value: str) -> Any:
    value = value.strip()
    if not value:
        return ""
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    return value


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def _strip_markdown_value(value: str) -> str:
    value = value.strip()
    if value.startswith("`") and value.endswith("`"):
        return value[1:-1].strip()
    return value


def _metadata_value(text: str, label: str) -> str:
    pattern = re.compile(rf"^-\s+{re.escape(label)}:\s*(.+?)\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    return _strip_markdown_value(match.group(1))


def _load_markdown_scenarios(repo_root: Path) -> list[ScenarioDef]:
    cases_dir = repo_root / "01-global-test-cases" / "01-canonical-test-cases"
    if not cases_dir.exists():
        return []

    out: list[ScenarioDef] = []
    for path in sorted(cases_dir.glob("*.md")):
        if path.name.startswith("00-"):
            continue
        text = path.read_text(encoding="utf-8")
        case_id = _metadata_value(text, "Case ID")
        name = ""
        title_match = re.search(r"^#\s+([A-Z]+-\d{3})\s+-\s+(.+?)\s*$", text, re.MULTILINE)
        if title_match:
            case_id = case_id or title_match.group(1).strip()
            name = title_match.group(2).strip()

        if not case_id:
            stem_match = re.match(r"^([A-Z]+-\d{3})\s+-\s+(.+)$", path.stem)
            if stem_match:
                case_id = stem_match.group(1).strip()
                name = name or stem_match.group(2).strip()

        if not re.match(r"^[A-Z]+-\d{3}$", case_id):
            continue

        out.append(
            ScenarioDef(
                scenario_id=case_id,
                name=name,
                module=_metadata_value(text, "Module"),
                status=_metadata_value(text, "Scenario Status"),
            )
        )
    return out


def _load_legacy_yaml_scenarios(repo_root: Path) -> list[ScenarioDef]:
    scenarios_path = repo_root / "01-standard-system" / "08-scenarios" / "scenarios.yaml"
    if not scenarios_path.exists():
        return []
    data = _read_yaml(scenarios_path)
    items = (data or {}).get("scenarios") if isinstance(data, dict) else None
    out: list[ScenarioDef] = []
    if not isinstance(items, list):
        return out
    for item in items:
        if not isinstance(item, dict):
            continue
        out.append(
            ScenarioDef(
                scenario_id=_safe_str(item.get("id")),
                name=_safe_str(item.get("name")),
                module=_safe_str(item.get("module")),
                status=_safe_str(item.get("status")),
            )
        )
    return [s for s in out if s.scenario_id]


def _load_scenarios(repo_root: Path) -> list[ScenarioDef]:
    markdown_scenarios = _load_markdown_scenarios(repo_root)
    if markdown_scenarios:
        return markdown_scenarios
    return _load_legacy_yaml_scenarios(repo_root)


def _scope_filter(scenarios: list[ScenarioDef], scope: dict[str, Any] | None) -> list[ScenarioDef]:
    if not scope:
        return scenarios
    modules = scope.get("modules")
    scenario_ids = scope.get("scenarios")

    filtered = scenarios
    if isinstance(modules, list) and modules:
        module_set = {str(m) for m in modules if str(m).strip()}
        filtered = [s for s in filtered if s.module in module_set]
    if isinstance(scenario_ids, list) and scenario_ids:
        id_set = {str(i) for i in scenario_ids if str(i).strip()}
        filtered = [s for s in filtered if s.scenario_id in id_set]
    return filtered


def _ensure_report_shape(customer: str, report: dict[str, Any]) -> dict[str, Any]:
    out = report
    out.setdefault("customer", customer)
    out.setdefault("summary", {"pass_count": 0, "fail_count": 0})
    out.setdefault("findings_summary", {"total_findings": 0, "by_id": {}})
    out.setdefault("scenarios", {})
    if not isinstance(out["scenarios"], dict):
        out["scenarios"] = {}
    return out


def _seed_scenario(report: dict[str, Any], s: ScenarioDef) -> None:
    scenarios = report["scenarios"]
    if s.scenario_id not in scenarios or not isinstance(scenarios.get(s.scenario_id), dict):
        scenarios[s.scenario_id] = {
            "name": s.name,
            "module": s.module,
            "status": "NOT_RUN",
            "last_run": "",
            "tracking_value": "",
            "validation_result": "",
            "state": "",
            "history": [],
        }
        return

    entry = scenarios[s.scenario_id]
    # Preserve existing history and execution fields; only backfill metadata and defaults.
    entry.setdefault("name", s.name)
    entry.setdefault("module", s.module)
    entry.setdefault("status", "NOT_RUN")
    entry.setdefault("last_run", "")
    entry.setdefault("tracking_value", "")
    entry.setdefault("validation_result", "")
    entry.setdefault("state", "")
    entry.setdefault("history", [])


def _is_inert_not_run(entry: Any) -> bool:
    if not isinstance(entry, dict):
        return False
    history = entry.get("history", [])
    return (
        _safe_str(entry.get("status")) == "NOT_RUN"
        and _safe_str(entry.get("last_run")) == ""
        and _safe_str(entry.get("tracking_value")) == ""
        and _safe_str(entry.get("validation_result")) == ""
        and _safe_str(entry.get("state")) == ""
        and isinstance(history, list)
        and len(history) == 0
    )


def _prune_inert_out_of_scope(report: dict[str, Any], in_scope: list[ScenarioDef]) -> None:
    """Remove stale never-run rows that are outside the current run-config scope."""
    scenarios = report.get("scenarios")
    if not isinstance(scenarios, dict):
        return
    in_scope_ids = {s.scenario_id for s in in_scope}
    for scenario_id in list(scenarios.keys()):
        if scenario_id not in in_scope_ids and _is_inert_not_run(scenarios.get(scenario_id)):
            del scenarios[scenario_id]


def _recalc_summary(report: dict[str, Any]) -> None:
    pass_count = 0
    fail_count = 0
    for payload in report.get("scenarios", {}).values():
        if not isinstance(payload, dict):
            continue
        status = _safe_str(payload.get("status"))
        if status == "PASS":
            pass_count += 1
        elif status == "FAIL":
            fail_count += 1
    report["summary"] = {"pass_count": pass_count, "fail_count": fail_count}


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python scripts/sync_test_report.py <customer>", file=sys.stderr)
        return 2

    customer = argv[1].strip()
    if not customer:
        print("Customer must be non-empty", file=sys.stderr)
        return 2

    repo_root = Path(__file__).resolve().parents[1]
    customer_dir = repo_root / "02-customers" / customer
    if not customer_dir.exists():
        print(f"Missing customer folder: {customer_dir}", file=sys.stderr)
        return 2

    run_cfg_path = customer_dir / "run-config.yaml"
    scope = None
    if run_cfg_path.exists():
        run_cfg = _read_yaml(run_cfg_path)
        if isinstance(run_cfg, dict):
            scope = run_cfg.get("scope")

    all_scenarios = _load_scenarios(repo_root)
    in_scope = _scope_filter(all_scenarios, scope if isinstance(scope, dict) else None)

    report_path = customer_dir / "test-report.json"
    report = _read_json(report_path) if report_path.exists() else {}
    if not isinstance(report, dict):
        report = {}
    report = _ensure_report_shape(customer, report)

    for s in in_scope:
        _seed_scenario(report, s)

    if isinstance(scope, dict):
        _prune_inert_out_of_scope(report, in_scope)

    _recalc_summary(report)
    _write_json(report_path, report)
    print(f"Synced: {report_path} (seeded {len(in_scope)} scenarios)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
