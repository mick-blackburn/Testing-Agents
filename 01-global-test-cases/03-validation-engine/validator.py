"""Deterministic validation engine for agent execution."""

from __future__ import annotations

import re
from typing import Any


def _is_empty(value: Any) -> bool:
    return value is None or (isinstance(value, str) and value.strip() == "")


def validate(schema: dict[str, Any], level: str, data: dict[str, Any]) -> dict[str, Any]:
    """Validate runtime data against schema rules.

    Args:
        schema: Validation schema with `rules` list.
        level: Validation strictness indicator (e.g. strict, warning).
        data: Runtime data dictionary to validate.

    Returns:
        dict with keys: pass (bool), level (str), errors (list[dict]).
    """
    errors: list[dict[str, str]] = []
    for rule in schema.get("rules", []):
        field = rule.get("field", "")
        operator = rule.get("operator", "")
        expected = rule.get("value")
        actual = data.get(field)

        if operator == "required":
            if _is_empty(actual):
                errors.append({"field": field, "operator": operator, "message": "required value missing"})
        elif operator == "equals":
            if actual != expected:
                errors.append({"field": field, "operator": operator, "message": f"expected {expected}, got {actual}"})
        elif operator == "in":
            allowed = expected if isinstance(expected, list) else []
            if actual not in allowed:
                errors.append({"field": field, "operator": operator, "message": f"value {actual} not in allowed list"})
        elif operator == "regex":
            pattern = str(expected or "")
            if not re.match(pattern, str(actual or "")):
                errors.append({"field": field, "operator": operator, "message": f"value does not match pattern {pattern}"})
        else:
            errors.append({"field": field, "operator": operator, "message": "unsupported operator"})

    return {"pass": len(errors) == 0, "level": level, "errors": errors}
