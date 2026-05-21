"""Dry-run readiness harness for APA-001.

This script does not log in, resolve credentials, upload files, or drive a
browser. It checks whether the repository and customer runtime inputs are ready
for the AP Processor to execute APA-001 from AP Tasks > New Invoices.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCENARIO_ID = "APA-001"
SCENARIO_NAME = "New Non PO Invoice"
MODULE = "ap-automation"
ALLOWED_ENV_TYPES = {"uat", "test", "non-production", "nonprod", "sandbox"}


def _url_has_test_signal(url: str) -> bool:
    lowered = url.lower()
    return "-uat" in lowered or "-test" in lowered


def _url_is_confirmed_non_production(url: str, environment: dict[str, Any]) -> bool:
    environment_type = str(environment.get("environment_type", "")).strip().lower()
    return (
        bool(url.strip())
        and environment.get("url_confirmed") is True
        and environment_type in ALLOWED_ENV_TYPES
    )


@dataclass(frozen=True)
class Check:
    id: str
    status: str
    detail: str


def _strip_comment(line: str) -> str:
    quote: str | None = None
    for index, char in enumerate(line):
        if char in {"'", '"'}:
            quote = None if quote == char else char
        elif char == "#" and quote is None:
            return line[:index]
    return line


def _parse_scalar(value: str) -> Any:
    value = value.strip()
    if not value:
        return ""
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    lowered = value.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    return value


def _prepared_yaml_lines(text: str) -> list[tuple[int, str]]:
    lines: list[tuple[int, str]] = []
    for raw_line in text.splitlines():
        if raw_line.lstrip().startswith("#"):
            continue
        line = _strip_comment(raw_line).rstrip()
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        lines.append((indent, line.strip()))
    return lines


def read_simple_yaml(path: Path) -> dict[str, Any]:
    """Parse the limited YAML subset used by SoftCoOps runtime files."""
    lines = _prepared_yaml_lines(path.read_text(encoding="utf-8"))
    root: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(-1, root)]

    for index, (indent, content) in enumerate(lines):
        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if content.startswith("- "):
            if not isinstance(parent, list):
                continue
            item = content[2:].strip()
            if ":" in item:
                key, value = item.split(":", 1)
                child: dict[str, Any] = {key.strip(): _parse_scalar(value)}
                parent.append(child)
                stack.append((indent, child))
            else:
                parent.append(_parse_scalar(item))
            continue

        if ":" not in content or not isinstance(parent, dict):
            continue

        key, value = content.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value:
            parent[key] = _parse_scalar(value)
            continue

        child: Any = {}
        for next_indent, next_content in lines[index + 1 :]:
            if next_indent <= indent:
                break
            if next_content.startswith("- "):
                child = []
            break
        parent[key] = child
        stack.append((indent, child))

    return root


def _metadata_value(text: str, label: str) -> str:
    match = re.search(rf"^-\s+{re.escape(label)}:\s*(.+?)\s*$", text, re.MULTILINE)
    if not match:
        return ""
    value = match.group(1).strip()
    if value.startswith("`") and value.endswith("`"):
        return value[1:-1].strip()
    return value


def _check(condition: bool, check_id: str, ok: str, fail: str) -> Check:
    return Check(check_id, "PASS" if condition else "BLOCKED", ok if condition else fail)


def _find_user(account_setup: dict[str, Any], global_agent: str) -> dict[str, Any] | None:
    users = account_setup.get("users")
    if not isinstance(users, list):
        return None
    for user in users:
        if isinstance(user, dict) and user.get("global_agent") == global_agent:
            return user
    return None


def _credential_check(account_setup: dict[str, Any], global_agent: str, label: str) -> Check:
    user = _find_user(account_setup, global_agent)
    if not user:
        return Check(
            f"{global_agent}_mapping",
            "BLOCKED",
            f"{label} has no user mapping in agent-account-setup.yaml",
        )
    username_present = bool(str(user.get("username", "")).strip())
    secret_ref = str(user.get("secret_ref", "")).strip()
    secret_external = secret_ref.startswith("wincred://")
    active = user.get("active") is True
    if username_present and secret_external and active:
        return Check(
            f"{global_agent}_mapping",
            "PASS",
            f"{label} has an active username and external wincred secret reference",
        )
    return Check(
        f"{global_agent}_mapping",
        "BLOCKED",
        f"{label} mapping must be active and use an external wincred secret reference",
    )


def _scenario_entry(report: dict[str, Any]) -> dict[str, Any]:
    scenarios = report.setdefault("scenarios", {})
    if not isinstance(scenarios, dict):
        report["scenarios"] = {}
        scenarios = report["scenarios"]
    entry = scenarios.setdefault(SCENARIO_ID, {})
    if not isinstance(entry, dict):
        scenarios[SCENARIO_ID] = {}
        entry = scenarios[SCENARIO_ID]
    return entry


def _recalc_summary(report: dict[str, Any]) -> None:
    pass_count = 0
    fail_count = 0
    for payload in report.get("scenarios", {}).values():
        if not isinstance(payload, dict):
            continue
        status = str(payload.get("status", ""))
        if status == "PASS":
            pass_count += 1
        elif status == "FAIL":
            fail_count += 1
    report["summary"] = {"pass_count": pass_count, "fail_count": fail_count}


def _record_report(
    report_path: Path,
    run_id: str,
    tracking_value: str,
    checks: list[Check],
    live_execution_possible: bool,
) -> None:
    report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
    if not isinstance(report, dict):
        report = {}
    report.setdefault("customer", "softcoops")
    report.setdefault("findings_summary", {"total_findings": 0, "by_id": {}})

    blockers = [check for check in checks if check.status == "BLOCKED"]
    entry = _scenario_entry(report)
    entry["name"] = SCENARIO_NAME
    entry["module"] = MODULE
    entry["status"] = "DRY_RUN_PASS" if live_execution_possible else "FAIL"
    entry["last_run"] = run_id
    entry["tracking_value"] = tracking_value
    entry["validation_result"] = "DRY_RUN_PASS" if live_execution_possible else "DRY_RUN_BLOCKED"
    entry["state"] = "DRY_RUN_READY" if live_execution_possible else "DRY_RUN_BLOCKED"
    entry.setdefault("history", [])
    if isinstance(entry["history"], list):
        entry["history"].append(
            {
                "run_id": run_id,
                "result": entry["validation_result"],
                "reason": "dry_run_static_checks",
            }
        )
    entry["dry_run"] = {
        "run_id": run_id,
        "tracking_value": tracking_value,
        "checked_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "live_execution_possible": live_execution_possible,
        "checks": [asdict(check) for check in checks],
        "blockers": [asdict(check) for check in blockers],
    }
    _recalc_summary(report)
    report_path.write_text(json.dumps(report, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def run(customer: str, record: bool) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    customer_dir = repo_root / "02-customers" / customer
    canonical_path = repo_root / "01-global-test-cases" / "01-canonical-test-cases" / f"{SCENARIO_ID} - {SCENARIO_NAME}.md"
    agent_path = repo_root / "00-global-agents" / "auto-ap-user.md"
    run_config_path = customer_dir / "run-config.yaml"
    customer_config_path = customer_dir / "customer-config.yaml"
    account_setup_path = customer_dir / "agent-account-setup.yaml"
    data_path = customer_dir / "data" / "ap-non-po.yaml"
    manifest_path = customer_dir / "data" / "non_po_invoices" / "manifest.yaml"
    findings_path = customer_dir / "findings" / "findings.yaml"
    ui_actions_path = repo_root / "01-global-test-cases" / "02-ui-actions" / "ap" / "invoice-actions.py"
    report_path = customer_dir / "test-report.json"

    required_paths = [
        canonical_path,
        agent_path,
        run_config_path,
        customer_config_path,
        account_setup_path,
        data_path,
        manifest_path,
        findings_path,
        ui_actions_path,
    ]
    checks = [
        _check(path.exists(), f"{path.name}_exists", f"{path.name} exists", f"Missing required file: {path}")
        for path in required_paths
    ]
    if any(check.status == "BLOCKED" for check in checks):
        live_execution_possible = False
    else:
        canonical = canonical_path.read_text(encoding="utf-8")
        agent_prompt = agent_path.read_text(encoding="utf-8")
        run_config = read_simple_yaml(run_config_path)
        customer_config = read_simple_yaml(customer_config_path)
        account_setup = read_simple_yaml(account_setup_path)
        data = read_simple_yaml(data_path)
        manifest = read_simple_yaml(manifest_path)
        findings = findings_path.read_text(encoding="utf-8")
        ui_actions = ui_actions_path.read_text(encoding="utf-8")

        scope = run_config.get("scope") if isinstance(run_config.get("scope"), dict) else {}
        scoped_modules = scope.get("modules") if isinstance(scope, dict) else []
        scoped_scenarios = scope.get("scenarios") if isinstance(scope, dict) else []
        environment = customer_config.get("environment") if isinstance(customer_config.get("environment"), dict) else {}
        env_url = str(environment.get("url", ""))
        environment_type = str(environment.get("environment_type", "")).strip().lower()
        allow_live_browser_run = environment.get("allow_live_browser_run") is True
        url_is_safe = _url_has_test_signal(env_url) or _url_is_confirmed_non_production(
            env_url, environment
        )
        ap_non_po = data.get("ap_non_po") if isinstance(data.get("ap_non_po"), dict) else {}
        files = manifest.get("files") if isinstance(manifest.get("files"), list) else []
        active_files = [item for item in files if isinstance(item, dict) and item.get("active") is True]
        document_rel = str(active_files[0].get("relative_path", "")) if active_files else ""
        document_path = repo_root / document_rel if document_rel else Path()
        create_action = re.search(
            r"async\s+def\s+create_non_po_invoice_from_scratch\(.*?\):(?P<body>.*?)(?:\n\nasync\s+def|\Z)",
            ui_actions,
            re.DOTALL,
        )
        create_body = create_action.group("body") if create_action else ""

        checks.extend(
            [
                _check(
                    _metadata_value(canonical, "Case ID") == SCENARIO_ID,
                    "canonical_case_id",
                    "Canonical case ID is APA-001",
                    "Canonical case ID is missing or is not APA-001",
                ),
                _check(
                    _metadata_value(canonical, "Module") == MODULE,
                    "canonical_module",
                    "Canonical module is ap-automation",
                    "Canonical module must be ap-automation",
                ),
                _check(
                    "AP Tasks > New Invoices" in canonical and "AP Tasks > New Invoices" in agent_prompt,
                    "new_invoices_scope_rule",
                    "Canonical case and AP Processor prompt require AP Tasks > New Invoices",
                    "AP Tasks > New Invoices scope rule is missing from canonical case or agent prompt",
                ),
                _check(
                    MODULE in scoped_modules and SCENARIO_ID in scoped_scenarios,
                    "run_scope",
                    "run-config scopes execution to APA-001/ap-automation",
                    "run-config must scope execution to APA-001/ap-automation",
                ),
                _check(
                    url_is_safe,
                    "environment_url_test_precondition",
                    "Environment URL is explicitly confirmed as non-production/UAT",
                    "Environment URL lacks a test marker and is not explicitly confirmed as non-production/UAT",
                ),
                _check(
                    environment_type in ALLOWED_ENV_TYPES,
                    "environment_type_precondition",
                    "Environment type is explicitly marked as non-production",
                    "Environment type is missing, unconfirmed, or not an allowed non-production value",
                ),
                _check(
                    allow_live_browser_run,
                    "allow_live_browser_run_flag",
                    "Live browser run is explicitly allowed by customer config",
                    "Live browser run is not explicitly allowed by customer config",
                ),
                _credential_check(account_setup, "ap-processor", "AP Processor"),
                _credential_check(account_setup, "delivery-consultant", "Delivery Consultant"),
                _check(
                    bool(str(ap_non_po.get("org", "")).strip()),
                    "ap_non_po_org",
                    "AP Non-PO org is configured",
                    "AP Non-PO org is missing",
                ),
                _check(
                    bool(str(ap_non_po.get("existing_case_id", "")).strip()),
                    "existing_case_id",
                    "Existing case ID is configured for queue-scoped Mode A",
                    "Existing case ID is missing for queue-scoped Mode A",
                ),
                _check(
                    bool(str(ap_non_po.get("vendor_identifier", "")).strip()),
                    "vendor_identifier",
                    "Vendor identifier is configured",
                    "Vendor identifier is missing",
                ),
                _check(
                    document_rel.endswith("Demo101.pdf") and document_path.exists(),
                    "demo101_pdf_path",
                    f"Demo101.pdf exists at {document_rel}",
                    "Demo101.pdf is missing or not active in manifest.yaml",
                ),
                _check(
                    "open_new_invoices_queue" in ui_actions
                    and "assert_new_invoices_context" in ui_actions
                    and "open_case_from_new_invoices" in ui_actions,
                    "queue_scoped_ui_actions",
                    "Queue-scoped New Invoices UI actions exist",
                    "Required queue-scoped New Invoices UI actions are missing",
                ),
                _check(
                    bool(create_action)
                    and "missing_ui_action" not in create_body
                    and "LIVE_UI_DISCOVERY_REQUIRED" not in create_body
                    and "raise RuntimeError" not in create_body,
                    "create_non_po_invoice_from_scratch",
                    "create_non_po_invoice_from_scratch is mapped",
                    "create_non_po_invoice_from_scratch remains fail-closed or requires live UI discovery",
                ),
                _check(
                    "execution_env_upload_root_restriction" not in findings,
                    "upload_root_restriction",
                    "No current upload-root restriction finding is recorded",
                    "FAILED_UPLOAD_FILE_ROOT_RESTRICTION remains a recorded live-run blocker",
                ),
            ]
        )

        if "ap_non_po_access_missing_new_invoices" in findings:
            checks.append(
                Check(
                    "new_invoices_access_history",
                    "WARN",
                    "Prior access finding exists; dry-run cannot verify current live queue visibility",
                )
            )

        live_execution_possible = not any(check.status == "BLOCKED" for check in checks)

    run_stamp = datetime.now(timezone.utc).astimezone().strftime("%Y%m%d-%H%M%S")
    run_id = f"DRYRUN-{run_stamp}"
    tracking_value = f"TEST-{SCENARIO_ID}-{run_stamp}"

    result = {
        "customer": customer,
        "scenario_id": SCENARIO_ID,
        "run_id": run_id,
        "tracking_value": tracking_value,
        "live_execution_possible": live_execution_possible,
        "checks": [asdict(check) for check in checks],
    }
    print(json.dumps(result, indent=2))

    if record:
        _record_report(report_path, run_id, tracking_value, checks, live_execution_possible)
        print(f"Recorded dry-run result in: {report_path}")

    return 0 if live_execution_possible else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Dry-run APA-001 readiness for a customer")
    parser.add_argument("customer", nargs="?", default="softcoops")
    parser.add_argument("--record", action="store_true", help="record dry-run result in customer test-report.json")
    args = parser.parse_args()
    return run(args.customer, args.record)


if __name__ == "__main__":
    raise SystemExit(main())
