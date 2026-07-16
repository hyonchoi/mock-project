# Mock Project

A simple data transformation module for filtering, mapping, and converting record-based data.

## Project Structure

```
.
├── CHANGELOG.md              # Version history
├── README.md                 # This file
├── TODOS.md                  # Active task tracker
├── security_audit_test.py    # Automated security audit script
├── src/
│   ├── __init__.py           # Package init
│   └── transform.py          # Core transformation functions
├── tests/
│   ├── __init__.py           # Package init
│   └── test_transform.py     # Unit tests (10 tests)
└── docs/
    └── pipeline/              # Pipeline review artifacts
        ├── TODO-1-plan.md         # High-level plan
        ├── TODO-1-impl-plan.md    # Implementation plan
        ├── ceo-review.md          # CEO review
        ├── design-review.md       # Design review
        ├── eng-review.md          # Engineering review
        ├── dx-review.md           # Developer Experience review
        └── cso-security-review.md # CSO Security review
```

## Quick Start

```python
from src.transform import filter_by, map_fields, convert_type, pipeline, make_filter, make_map, make_convert

# Filter records
data = [{"name": "alice", "age": 30}, {"name": "bob", "age": 25}]
result = filter_by(data, "age", 30)

# Rename fields
result = map_fields(data, {"name": "full_name"})

# Convert types
result = convert_type(data, "age", int)

# Compose transformations via pipeline
transforms = [
    make_convert("age", int),
    make_filter("age", 30),
    make_map({"name": "full_name"}),
]
result = pipeline(data, *transforms)
```

## API Reference

### `filter_by(data, field, value)`
Filter records where `field` equals `value`. Returns a new list with matching records.

### `map_fields(data, field_map)`
Rename fields according to `field_map` (dict of old_name → new_name). Unmapped fields are kept as-is.

### `convert_type(data, field, target_type)`
Convert the value of `field` to `target_type` in each record. Records where the field is missing or conversion fails are kept unchanged.

### `pipeline(data, *transforms)`
Apply a sequence of transformation functions to `data`, passing the output of each as input to the next.

### `make_filter(field, value)`
Factory: returns a filter transformation function.

### `make_map(field_map)`
Factory: returns a field mapping transformation function.

### `make_convert(field, target_type)`
Factory: returns a type conversion transformation function.

## Testing

```bash
pytest tests/ -v
```

## Security

This module has undergone a CSO security review. See `docs/pipeline/cso-security-review.md` for findings.

**Status: FAILED — remediation required.** See `CHANGELOG.md` for details.
