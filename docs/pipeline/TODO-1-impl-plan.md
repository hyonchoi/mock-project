# TODO-1: Implement mock data transformation module

> Converted from autoplan review (docs/pipeline/TODO-1-plan.md)
> Overall review score: 8.27/10 (CEO 8.2, Eng 8.4, DX 8.2)

## Goal

Create a mock data transformation module for integration testing — a simple, stateless library that supports filtering, mapping, and type conversion operations via a clean public API.

## Approach

- **Module structure:** `src/transform/` with `__init__.py`, `core.py`, `builders.py`, `types.py`
- **Public API:** `transform(data, rules)`, `pipeline(*steps)`, plus builders `make_filter()`, `make_map()`, `make_convert()`
- **Stateless operations** for test reproducibility
- **Explicit type contracts** on input/output
- **Builder pattern** for ergonomic rule construction
- **Edge cases:** empty input returns no-op, null values skip/propagate by config, type mismatch raises TypeError, large datasets processed in chunks

## File List

1. `src/transform/__init__.py` — Public API exports (`transform`, `pipeline`, builders)
2. `src/transform/types.py` — Data types: `Rule`, `TransformStep`, `Pipeline`
3. `src/transform/builders.py` — Builder functions: `make_filter`, `make_map`, `make_convert`
4. `src/transform/core.py` — Transformation engine: validation, transform logic, pipeline execution

## Step-by-step implementation

### Step 1: Define types (`src/transform/types.py`)

Create the core data structures that represent transformation rules and pipelines.

```python
# src/transform/types.py
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable

@dataclass
class Rule:
    """A single transformation rule."""
    kind: str          # "filter" | "map" | "convert"
    field: str
    target: str | None = None
    condition: str | None = None
    target_type: str | None = None

@dataclass
class TransformStep:
    """One step in a transformation pipeline."""
    fn: Callable[[dict], dict]
    name: str = ""

@dataclass
class Pipeline:
    """Ordered sequence of TransformSteps."""
    steps: list[TransformStep] = field(default_factory=list)

    def add(self, step: TransformStep) -> Pipeline:
        self.steps.append(step)
        return self

    def __call__(self, data: dict) -> dict:
        result = data
        for step in self.steps:
            result = step.fn(result)
        return result
```

### Step 2: Implement builder functions (`src/transform/builders.py`)

Create ergonomic builders for constructing `Rule` objects.

```python
# src/transform/builders.py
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
```

### Step 3: Implement the transformation engine (`src/transform/core.py`)

Build the core logic that validates input and applies rules.

```python
# src/transform/core.py
from __future__ import annotations
from typing import Any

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
        return data  # skip missing fields
    # Simple condition matching
    if val == rule.condition:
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
        if not result:
            break
    return result


def pipeline(*steps: TransformStep) -> Pipeline:
    """Create a Pipeline from TransformStep objects."""
    return Pipeline(list(steps))
```

### Step 4: Wire up the public API (`src/transform/__init__.py`)

Export the public interface.

```python
# src/transform/__init__.py
from .core import transform, pipeline
from .builders import make_filter, make_map, make_convert
from .types import Rule, TransformStep, Pipeline

__all__ = [
    "transform",
    "pipeline",
    "make_filter",
    "make_map",
    "make_convert",
    "Rule",
    "TransformStep",
    "Pipeline",
]
```

## Testing

Tests should cover:

- `transform()` with empty input returns empty dict
- `transform()` with no rules returns input unchanged
- `make_filter` keeps/removes records based on condition
- `make_map` copies field to target key
- `make_convert` casts field values to target type
- Type mismatch raises `TypeError` with context
- Pipeline chains multiple steps correctly
- Null values are skipped or propagated based on config

## Out of scope

- Plugin architecture (deferred to follow-up)
- Fixture versioning system
- Automated fixture generation
- Async support
