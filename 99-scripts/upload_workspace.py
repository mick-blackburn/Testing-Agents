"""Validate or stage APA-001 upload files without launching a browser."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dry_run_apa001 import read_simple_yaml


DEFAULT_SCENARIO = "APA-001"


def _active_manifest_file(manifest: dict[str, Any]) -> dict[str, Any] | None:
    files = manifest.get("files")
    if not isinstance(files, list):
        return None
    for item in files:
        if isinstance(item, dict) and item.get("active") is True:
            return item
    return None


def _is_relative_repo_path(path_text: str) -> bool:
    path = Path(path_text)
    return path_text.strip() != "" and not path.is_absolute() and ".." not in path.parts


def prepare_upload_file(customer: str, scenario: str, run_id: str, stage: bool) -> dict[str, Any]:
    repo_root = Path(__file__).resolve().parents[1]
    customer_dir = repo_root / "02-customers" / customer
    manifest_path = customer_dir / "data" / "non_po_invoices" / "manifest.yaml"
    manifest = read_simple_yaml(manifest_path)
    active = _active_manifest_file(manifest)

    result: dict[str, Any] = {
        "customer": customer,
        "scenario": scenario,
        "run_id": run_id,
        "stage_requested": stage,
        "upload_safe": False,
        "source_path": "",
        "staged_path": "",
        "allowed_workspace": "",
        "checks": [],
    }

    if active is None:
        result["checks"].append(
            {"id": "active_manifest_file", "status": "BLOCKED", "detail": "No active upload file in manifest"}
        )
        return result

    relative_path = str(active.get("relative_path", ""))
    result["source_path"] = relative_path
    if not _is_relative_repo_path(relative_path):
        result["checks"].append(
            {
                "id": "source_path_shape",
                "status": "BLOCKED",
                "detail": "Upload source path must be repo-relative and must not contain parent traversal",
            }
        )
        return result

    source_path = (repo_root / relative_path).resolve()
    if not source_path.exists() or not source_path.is_file():
        result["checks"].append(
            {"id": "source_file_exists", "status": "BLOCKED", "detail": f"Missing source file: {source_path}"}
        )
        return result

    allowed_workspace = (customer_dir / "runtime" / "upload-workspace" / run_id).resolve()
    result["allowed_workspace"] = str(allowed_workspace)
    staged_path = (allowed_workspace / source_path.name).resolve()
    result["staged_path"] = str(staged_path)

    if allowed_workspace not in staged_path.parents:
        result["checks"].append(
            {
                "id": "staged_path_containment",
                "status": "BLOCKED",
                "detail": "Resolved staged path is outside the allowed upload workspace",
            }
        )
        return result

    result["checks"].append(
        {"id": "source_file_exists", "status": "PASS", "detail": str(source_path)}
    )
    result["checks"].append(
        {
            "id": "staged_path_containment",
            "status": "PASS",
            "detail": "Resolved staged path stays inside the allowed upload workspace",
        }
    )

    if stage:
        allowed_workspace.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, staged_path)
        result["checks"].append(
            {"id": "file_staged", "status": "PASS", "detail": str(staged_path)}
        )
    else:
        result["checks"].append(
            {
                "id": "file_staged",
                "status": "DRY_RUN",
                "detail": "Use --stage to copy the file before a controlled browser run",
            }
        )

    result["upload_safe"] = True
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate or stage APA-001 upload files without browser access"
    )
    parser.add_argument("--customer", default="softcoops")
    parser.add_argument("--scenario", default=DEFAULT_SCENARIO)
    parser.add_argument(
        "--run-id",
        default=datetime.now(timezone.utc).astimezone().strftime("DRYRUN-%Y%m%d-%H%M%S"),
    )
    parser.add_argument(
        "--stage",
        action="store_true",
        help="Copy the active source PDF into the allowed upload workspace",
    )
    args = parser.parse_args()

    result = prepare_upload_file(args.customer, args.scenario, args.run_id, args.stage)
    print(json.dumps(result, indent=2))
    return 0 if result.get("upload_safe") else 1


if __name__ == "__main__":
    raise SystemExit(main())
