"""Promote recurring findings to global watchlist.

Rules:
- 2+ occurrences: promote
- 3+ occurrences: high confidence
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CUSTOMER_FINDINGS = ROOT / "02-customers" / "softcoops" / "findings" / "findings.yaml"
GLOBAL_VARIANTS = ROOT / "01-global-test-definitions" / "system-variants" / "things-to-watch.yaml"


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def save_yaml(path: Path, payload: dict) -> None:
    with path.open("w", encoding="utf-8") as fh:
        yaml.safe_dump(payload, fh, sort_keys=False)


def main() -> None:
    customer = load_yaml(CUSTOMER_FINDINGS)
    global_watch = load_yaml(GLOBAL_VARIANTS)
    global_watch.setdefault("variants", [])

    finding_ids = [f.get("id", "") for f in customer.get("findings", []) if f.get("id")]
    counts = Counter(finding_ids)
    existing_ids = {v.get("id") for v in global_watch["variants"]}

    for finding_id, count in counts.items():
        if count < 2 or finding_id in existing_ids:
            continue
        confidence = "high" if count >= 3 else "normal"
        global_watch["variants"].append(
            {
                "id": finding_id,
                "occurrences": count,
                "confidence": confidence,
                "source": "softcoops",
            }
        )

    save_yaml(GLOBAL_VARIANTS, global_watch)


if __name__ == "__main__":
    main()
