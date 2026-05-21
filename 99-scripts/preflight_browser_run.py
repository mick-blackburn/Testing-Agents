"""Fail-closed browser-run preflight for APA-001.

This entrypoint defaults to dry-run only. It never launches a browser in its
current state because the live APA-001 runner has not been implemented.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from dry_run_apa001 import read_simple_yaml
from upload_workspace import prepare_upload_file


ALLOWED_ENV_TYPES = {"uat", "test", "non-production", "nonprod", "sandbox"}
REQUIRED_SCENARIO = "APA-001"
REQUIRED_CUSTOMER = "softcoops"


def _url_has_test_signal(url: str) -> bool:
    lowered = url.lower()
    return bool(
        re.search(r"(^|[./_-])(uat|test|nonprod|sandbox)([./_-]|$)", lowered)
        or "-uat" in lowered
        or "-test" in lowered
    )


def _url_is_confirmed_non_production(url: str, environment: dict[str, Any]) -> bool:
    environment_type = str(environment.get("environment_type", "")).strip().lower()
    return (
        bool(url.strip())
        and environment.get("url_confirmed") is True
        and environment_type in ALLOWED_ENV_TYPES
    )


def _environment_checks(config: dict[str, Any]) -> list[dict[str, str]]:
    environment = config.get("environment") if isinstance(config.get("environment"), dict) else {}
    url = str(environment.get("url", ""))
    environment_type = str(environment.get("environment_type", "")).strip().lower()
    allow_live = environment.get("allow_live_browser_run") is True
    url_safe = _url_has_test_signal(url) or _url_is_confirmed_non_production(
        url, environment
    )
    checks: list[dict[str, str]] = []
    checks.append(
        {
            "id": "environment_type",
            "status": "PASS" if environment_type in ALLOWED_ENV_TYPES else "BLOCKED",
            "detail": environment_type or "missing",
        }
    )
    checks.append(
        {
            "id": "environment_url_test_signal",
            "status": "PASS" if url_safe else "BLOCKED",
            "detail": url or "missing",
        }
    )
    checks.append(
        {
            "id": "allow_live_browser_run",
            "status": "PASS" if allow_live else "BLOCKED",
            "detail": str(allow_live),
        }
    )
    return checks


def _scope_checks(run_config: dict[str, Any], customer: str, scenario: str) -> list[dict[str, Any]]:
    scope = run_config.get("scope") if isinstance(run_config.get("scope"), dict) else {}
    modules = scope.get("modules") if isinstance(scope, dict) else []
    scenarios = scope.get("scenarios") if isinstance(scope, dict) else []
    return [
        {
            "id": "customer_scope",
            "status": "PASS" if customer == REQUIRED_CUSTOMER else "BLOCKED",
            "detail": customer,
        },
        {
            "id": "scenario_argument",
            "status": "PASS" if scenario == REQUIRED_SCENARIO else "BLOCKED",
            "detail": scenario,
        },
        {
            "id": "run_config_single_scenario",
            "status": "PASS" if scenarios == [REQUIRED_SCENARIO] else "BLOCKED",
            "detail": scenarios,
        },
        {
            "id": "run_config_module",
            "status": "PASS" if modules == ["ap-automation"] else "BLOCKED",
            "detail": modules,
        },
    ]


def _confirmation_checks(args: argparse.Namespace) -> list[dict[str, str]]:
    return [
        {
            "id": "confirm_non_production",
            "status": "PASS" if args.confirm_non_production else "BLOCKED",
            "detail": str(args.confirm_non_production),
        },
        {
            "id": "confirm_credentials_local_only",
            "status": "PASS" if args.confirm_credentials_local_only else "BLOCKED",
            "detail": str(args.confirm_credentials_local_only),
        },
        {
            "id": "confirm_browser_run",
            "status": "PASS" if args.confirm_browser_run else "BLOCKED",
            "detail": str(args.confirm_browser_run),
        },
    ]


def _flatten_status(items: list[dict[str, Any]]) -> bool:
    return not any(item.get("status") == "BLOCKED" for item in items)


def main() -> int:
    parser = argparse.ArgumentParser(description="Preflight a future APA-001 browser run")
    parser.add_argument("--customer", required=True)
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--preflight-only", action="store_true", default=True)
    parser.add_argument("--confirm-non-production", action="store_true")
    parser.add_argument("--confirm-credentials-local-only", action="store_true")
    parser.add_argument("--confirm-browser-run", action="store_true")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    customer_dir = repo_root / "02-customers" / args.customer
    customer_config = read_simple_yaml(customer_dir / "customer-config.yaml")
    run_config = read_simple_yaml(customer_dir / "run-config.yaml")
    upload_result = prepare_upload_file(
        args.customer, args.scenario, args.run_id, stage=False
    )

    checks: list[dict[str, Any]] = []
    checks.extend(_scope_checks(run_config, args.customer, args.scenario))
    checks.extend(_environment_checks(customer_config))
    checks.extend(_confirmation_checks(args))
    checks.append(
        {
            "id": "upload_workspace_preflight",
            "status": "PASS" if upload_result.get("upload_safe") else "BLOCKED",
            "detail": upload_result.get("staged_path") or "not upload-safe",
        }
    )
    checks.append(
        {
            "id": "live_runner_implemented",
            "status": "BLOCKED",
            "detail": "LIVE_UI_DISCOVERY_REQUIRED: browser runner is a fail-closed skeleton only",
        }
    )

    would_run = [args.scenario] if _flatten_status(checks[:-1]) else []
    result = {
        "mode": "preflight_only",
        "customer": args.customer,
        "scenario": args.scenario,
        "run_id": args.run_id,
        "would_run": would_run,
        "checks": checks,
        "upload_workspace": upload_result,
        "metrics_baseline": {
            "scenario": args.scenario,
            "run_id": args.run_id,
            "start_time": "PENDING_FIRST_LIVE_RUN",
            "end_time": "PENDING_FIRST_LIVE_RUN",
            "manual_effort_estimate": "PENDING_SME_ESTIMATE",
            "agent_execution_time": "PENDING_FIRST_LIVE_RUN",
            "automation_coverage_percentage": "PENDING_FIRST_LIVE_RUN",
            "blocker_count": sum(1 for item in checks if item.get("status") == "BLOCKED"),
            "blocker_category": "preflight",
            "status": "NOT_RUN",
            "evidence_path": "PENDING_FIRST_LIVE_RUN",
        },
        "live_browser_launch": "BLOCKED",
    }
    print(json.dumps(result, indent=2))

    if not args.preflight_only:
        print("Live mode is not implemented and remains fail-closed.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
