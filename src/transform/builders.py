from __future__ import annotations
from .types import Rule

def make_filter(field: str, condition: str) -> Rule:
    """Create a filter rule: keep records where field matches condition."""
    return Rule(kind="filter", field=field, condition=condition)

def make_map(field: str, target: str) -> Rule:
    """Create a map rule: copy/rename field to target."""
    return Rule(kind="map", field=field, target=target)

def make_convert(field: str, target_type: str) -> Rule:
    """Create a convert rule: cast field to target_type."""
    return Rule(kind="convert", field=field, target_type=target_type)
