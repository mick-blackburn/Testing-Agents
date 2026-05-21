"""Render a customer-facing Markdown report from a customer's test-report.json.

This does not control execution flow. It only formats the cumulative report
into a shareable artifact for Delivery/customer review.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ScenarioRow:
    scenario_id: str
    name: str
    module: str
    status: str
    last_run: str
    tracking_value: str
    validation_result: str
    state: str


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _safe_str(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def _extract_scenarios(report: dict[str, Any]) -> list[ScenarioRow]:
    scenarios = report.get("scenarios") or {}
    rows: list[ScenarioRow] = []
    if not isinstance(scenarios, dict):
        return rows
    for scenario_id, payload in scenarios.items():
        if not isinstance(payload, dict):
            continue
        rows.append(
            ScenarioRow(
                scenario_id=_safe_str(scenario_id),
                name=_safe_str(payload.get("name", "")),
                module=_safe_str(payload.get("module", "")),
                status=_safe_str(payload.get("status", "")),
                last_run=_safe_str(payload.get("last_run", "")),
                tracking_value=_safe_str(payload.get("tracking_value", "")),
                validation_result=_safe_str(payload.get("validation_result", "")),
                state=_safe_str(payload.get("state", "")),
            )
        )
    rows.sort(key=lambda r: r.scenario_id)
    return rows


def _summary_lines(report: dict[str, Any]) -> list[str]:
    summary = report.get("summary") or {}
    pass_count = _safe_str(summary.get("pass_count", "0"))
    fail_count = _safe_str(summary.get("fail_count", "0"))
    return [f"- Pass: {pass_count}", f"- Fail: {fail_count}"]


def _findings_lines(report: dict[str, Any]) -> list[str]:
    fs = report.get("findings_summary") or {}
    total = _safe_str(fs.get("total_findings", "0"))
    lines = [f"- Total findings: {total}"]
    by_id = fs.get("by_id") or {}
    if isinstance(by_id, dict) and by_id:
        for fid in sorted(by_id.keys()):
            lines.append(f"- {fid}: {_safe_str(by_id.get(fid))}")
    return lines


def _scenario_table(rows: list[ScenarioRow]) -> list[str]:
    lines = [
        "| Scenario | Name | Module | Status | Last Run | Tracking | Validation | State |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        lines.append(
            f"| {r.scenario_id} | {r.name} | {r.module} | {r.status} | {r.last_run} | {r.tracking_value} | {r.validation_result} | {r.state} |"
        )
    return lines


def render_markdown(customer: str, report: dict[str, Any]) -> str:
    now = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    customer_name = _safe_str(report.get("customer", customer))
    rows = _extract_scenarios(report)

    out: list[str] = []
    out.append(f"# Test Report (Customer: {customer_name})")
    out.append("")
    out.append(f"Generated: {now}")
    out.append("")
    out.append("## Summary")
    out.extend(_summary_lines(report))
    out.append("")
    out.append("## Scenario Results")
    if rows:
        out.extend(_scenario_table(rows))
    else:
        out.append("_No scenarios recorded yet._")
    out.append("")
    out.append("## Findings Summary")
    out.extend(_findings_lines(report))
    out.append("")
    out.append("## Notes")
    out.append(
        "- This report is cumulative per customer. It is sourced from test-report.json and preserves execution history."
    )
    out.append(
        "- A scenario can only be represented as passed to a customer when its Status is PASS and the last run is within the agreed test window."
    )
    out.append("")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python scripts/render_customer_test_report.py <customer>", file=sys.stderr)
        return 2

    customer = argv[1].strip()
    if not customer:
        print("Customer must be non-empty", file=sys.stderr)
        return 2

    repo_root = Path(__file__).resolve().parents[1]
    customer_dir = repo_root / "02-customers" / customer
    report_path = customer_dir / "test-report.json"
    if not report_path.exists():
        print(f"Missing report: {report_path}", file=sys.stderr)
        return 2

    report = _load_json(report_path)
    md = render_markdown(customer, report)

    # Customer-facing artifact lives beside the cumulative JSON report.
    out_path = customer_dir / "customer-test-report.md"
    out_path.write_text(md, encoding="utf-8")
    print(f"Wrote: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
