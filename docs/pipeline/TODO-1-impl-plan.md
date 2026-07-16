# Data Transformation Module - Implementation Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Build a reusable data transformation module with filter, map, type conversion, and pipeline composition capabilities.

**Architecture:** Pure Python module with functional-style transformation functions. Each function accepts a list of dicts and returns a new list of dicts. A pipeline function composes multiple transformations sequentially.

**Tech Stack:** Python 3.stdlib only - no external dependencies. Uses typing for type hints and pytest for testing.

---

### Task 1: Set up project structure

**Objective:** Create the src/ and tests/ directories with __init__.py files.

**Files:**
- Create: src/__init__.py
- Create: tests/__init__.py

**Step 1:** Run: mkdir -p src tests && touch src/__init__.py tests/__init__.py

**Step 2:** Verify: find src tests -type f (Expected: src/__init__.py, tests/__init__.py)

**Step 3:** Commit: git add src/ tests/ && git commit -m "chore: create src/ and tests/ package structure"

---

### Task 2: Implement filter_by function

**Objective:** Create a function that filters a list of records by a field matching a value.

**Files:**
- Create: src/transform.py
- Create: tests/test_transform.py

**Step 1: Write failing test**

```python
from src.transform import filter_by


def test_filter_by_exact_match():
    data = [
        {"name": "alice", "age": 30},
        {"name": "bob", "age": 25},
        {"name": "charlie", "age": 30},
    ]
    result = filter_by(data, "age", 30)
    assert result == [
        {"name": "alice", "age": 30},
        {"name": "charlie", "age": 30},
    ]
```

**Step 2: Run test to verify failure**

Run: `python -m pytest tests/test_transform.py::test_filter_by_exact_match -v`
Expected: FAIL - ImportError or AssertionError

**Step 3: Write minimal implementation**

```python
# src/transform.py
from typing import Any, List, Dict


def filter_by(data: List[Dict[str, Any]], field: str, value: Any) -> List[Dict[str, Any]]:
    """Filter records where field equals value."""
    return [record for record in data if record.get(field) == value]
```

**Step 4: Run test to verify pass**

Run: `python -m pytest tests/test_transform.py::test_filter_by_exact_match -v`
Expected: PASS

**Step 5-6: Add edge case tests**

```python
def test_filter_by_no_match():
    data = [{"name": "alice", "age": 30}]
    result = filter_by(data, "age", 99)
    assert result == []


def test_filter_by_empty():
    result = filter_by([], "age", 30)
    assert result == []
```

**Step 7: Run all filter_by tests**

Run: `python -m pytest tests/test_transform.py -v -k filter_by`
Expected: 3 passed

**Step 8: Commit**

Run: `git add src/transform.py tests/test_transform.py && git commit -m "feat: add filter_by transformation function"`

---

### Task 3: Implement map_fields function

**Objective:** Create a function that renames/remaps fields in each record.

**Files:**
- Modify: src/transform.py
- Modify: tests/test_transform.py

**Step 1: Write failing test**

```python
from src.transform import map_fields


def test_map_fields_rename():
    data = [{"name": "alice", "age": 30}]
    field_map = {"name": "full_name", "age": "years"}
    result = map_fields(data, field_map)
    assert result == [{"full_name": "alice", "years": 30}]
```

**Step 2: Run test to verify failure**

Run: `python -m pytest tests/test_transform.py::test_map_fields_rename -v`
Expected: FAIL - ImportError

**Step 3: Write minimal implementation**

Add to src/transform.py:

```python
def map_fields(data: List[Dict[str, Any]], field_map: Dict[str, str]) -> List[Dict[str, Any]]:
    """Rename fields according to field_map (old_name -> new_name)."""
    result = []
    for record in data:
        new_record = {}
        for key, value in record.items():
            new_key = field_map.get(key, key)
            new_record[new_key] = value
        result.append(new_record)
    return result
```

**Step 4: Run test to verify pass**

Run: `python -m pytest tests/test_transform.py::test_map_fields_rename -v`
Expected: PASS

**Step 5-6: Add edge cases**

```python
def test_map_fields_partial():
    data = [{"a": 1, "b": 2}]
    result = map_fields(data, {"a": "x"})
    assert result == [{"x": 1, "b": 2}]


def test_map_fields_empty_map():
    data = [{"a": 1}]
    result = map_fields(data, {})
    assert result == [{"a": 1}]
```

**Step 7: Run all map_fields tests**

Run: `python -m pytest tests/test_transform.py -v -k map_fields`
Expected: 3 passed

**Step 8: Commit**

Run: `git add src/transform.py tests/test_transform.py && git commit -m "feat: add map_fields transformation function"`

---

### Task 4: Implement convert_type function

**Objective:** Create a function that converts a field value to a specified type.

**Files:**
- Modify: src/transform.py
- Modify: tests/test_transform.py

**Step 1: Write failing test**

```python
from src.transform import convert_type


def test_convert_type_string_to_int():
    data = [{"value": "42"}, {"value": "7"}]
    result = convert_type(data, "value", int)
    assert result == [{"value": 42}, {"value": 7}]
```

**Step 2: Run test to verify failure**

Run: `python -m pytest tests/test_transform.py::test_convert_type_string_to_int -v`
Expected: FAIL - ImportError

**Step 3: Write minimal implementation**

Add to src/transform.py:

```python
from typing import Type


def convert_type(
    data: List[Dict[str, Any]], field: str, target_type: Type[Any]
) -> List[Dict[str, Any]]:
    """Convert the value of a field to target_type in each record."""
    result = []
    for record in data:
        new_record = dict(record)
        if field in new_record:
            new_record[field] = target_type(new_record[field])
        result.append(new_record)
    return result
```

**Step 4: Run test to verify pass**

Run: `python -m pytest tests/test_transform.py::test_convert_type_string_to_int -v`
Expected: PASS

**Step 5: Add edge case - field missing**

```python
def test_convert_type_missing_field():
    data = [{"other": "42"}]
    result = convert_type(data, "value", int)
    assert result == [{"other": "42"}]
```

**Step 6: Run all convert_type tests**

Run: `python -m pytest tests/test_transform.py -v -k convert_type`
Expected: 2 passed

**Step 7: Commit**

Run: `git add src/transform.py tests/test_transform.py && git commit -m "feat: add convert_type transformation function"`

---

### Task 5: Implement pipeline function

**Objective:** Create a composable pipeline that applies multiple transformations sequentially.

**Files:**
- Modify: src/transform.py
- Modify: tests/test_transform.py

**Step 1: Write failing test**

```python
from src.transform import pipeline, make_filter, make_map, make_convert


def test_pipeline_composes_transforms():
    data = [
        {"name": "alice", "age": "30"},
        {"name": "bob", "age": "25"},
        {"name": "charlie", "age": "30"},
    ]
    transforms = [
        make_convert("age", int),
        make_filter("age", 30),
        make_map({"name": "full_name"}),
    ]
    result = pipeline(data, *transforms)
    assert result == [
        {"full_name": "alice", "age": 30},
        {"full_name": "charlie", "age": 30},
    ]
```

**Step 2: Run test to verify failure**

Run: `python -m pytest tests/test_transform.py::test_pipeline_composes_transforms -v`
Expected: FAIL - ImportError

**Step 3: Write implementation with transformation builders**

Add to src/transform.py:

```python
from typing import Callable


def make_filter(field: str, value: Any) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a filter transformation function."""
    return lambda data: filter_by(data, field, value)


def make_map(field_map: Dict[str, str]) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a field mapping transformation function."""
    return lambda data: map_fields(data, field_map)


def make_convert(
    field: str, target_type: Type[Any]
) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a type conversion transformation function."""
    return lambda data: convert_type(data, field, target_type)


def pipeline(
    data: List[Dict[str, Any]],
    *transforms: Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]
) -> List[Dict[str, Any]]:
    """Apply a sequence of transformations to data."""
    result = data
    for transform in transforms:
        result = transform(result)
    return result
```

**Step 4: Run test to verify pass**

Run: `python -m pytest tests/test_transform.py::test_pipeline_composes_transforms -v`
Expected: PASS

**Step 5: Add edge case - empty pipeline**

```python
def test_pipeline_empty():
    data = [{"a": 1}]
    result = pipeline(data)
    assert result is data
```

**Step 6: Run all tests**

Run: `python -m pytest tests/test_transform.py -v`
Expected: all pass (10+ tests)

**Step 7: Commit**

Run: `git add src/transform.py tests/test_transform.py && git commit -m "feat: add pipeline composition with make_filter/make_map/make_convert"`

---


### Task 6: Final verification and commit

**Objective:** Run the full test suite and finalize.

**Step 1:** Run: python -m pytest tests/ -v
Expected: all pass

**Step 2:** Verify module is importable

**Step 3:** git add -A && git commit -m "feat: complete data transformation module"

---

## Summary

| Task | File(s) | Tests | Estimate |
|------|---------|-------|----------|
| 1: Project structure | src/__init__.py, tests/__init__.py | - | 2 min |
| 2: filter_by | src/transform.py, tests/test_transform.py | 3 | 5 min |
| 3: map_fields | src/transform.py, tests/test_transform.py | 3 | 5 min |
| 4: convert_type | src/transform.py, tests/test_transform.py | 2 | 5 min |
| 5: pipeline | src/transform.py, tests/test_transform.py | 2 | 5 min |
| 6: Final verification | All | All | 2 min |
