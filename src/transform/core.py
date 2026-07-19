from __future__ import annotations

from .types import Rule, TransformStep, Pipeline


def validate(data: dict) -> None:
    """Raise TypeError if data is not a dict."""
    if not isinstance(data, dict):
        raise TypeError(f"Expected dict, got {type(data).__name__}")


def _apply_filter(data: dict, rule: Rule) -> dict:
    if rule.condition is None:
        return data
    val = data.get(rule.field)
    if val is None:
        return data  # missing field → pass through (no filter applied)
    # Handle type coercion: condition is always str from make_filter,
    # but val may be int/float/bool — compare both directions.
    if val == rule.condition or str(val) == rule.condition:
        return data
    return {}  # filtered out


def _apply_map(data: dict, rule: Rule) -> dict:
    result = dict(data)
    if rule.field in result and rule.target is not None:
        result[rule.target] = result[rule.field]
    return result


def _apply_convert(data: dict, rule: Rule) -> dict:
    result = dict(data)
    if rule.field not in result or rule.target_type is None:
        return result
    converter = {"str": str, "int": int, "float": float, "bool": bool}.get(
        rule.target_type
    )
    if converter is None:
        raise TypeError(f"Unknown target_type: {rule.target_type}")
    try:
        result[rule.field] = converter(result[rule.field])
    except (ValueError, TypeError) as e:
        raise TypeError(f"Cannot convert {rule.field} to {rule.target_type}: {e}")
    return result


_TRANSFORMERS = {
    "filter": _apply_filter,
    "map": _apply_map,
    "convert": _apply_convert,
}


def transform(data: dict, rules: list[Rule]) -> dict:
    """Apply a list of rules to data sequentially."""
    validate(data)
    if not rules:
        return data
    result = data
    for rule in rules:
        fn = _TRANSFORMERS.get(rule.kind)
        if fn is None:
            raise ValueError(f"Unknown rule kind: {rule.kind}")
        result = fn(result, rule)
        if not result:  # filter removed the record
            break
    return result


def pipeline(*steps: TransformStep) -> Pipeline:
    """Create a Pipeline from TransformStep objects."""
    return Pipeline(list(steps))
