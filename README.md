# Mock Project

Test fixture for the harness — implements mock feature A via a data transformation module.

## Project Structure

```
.
├── CLAUDE.md                  # Skill routing rules
├── TODOS.md                   # Active TODO backlog
├── CHANGELOG.md               # Release history
├── docs/
│   └── pipeline/              # Pipeline artifacts (plans, reviews, security)
│       ├── TODO-1-plan.md
│       ├── TODO-1-plan-gate.md
│       ├── TODO-1-impl-plan.md
│       └── TODO-1-cso-security-review.md
└── src/
    └── transform/             # TODO-1: mock data transformation module
        ├── __init__.py        # Public API re-exports
        ├── types.py           # Rule, TransformStep, Pipeline dataclasses
        ├── builders.py        # make_filter, make_map, make_convert helpers
        └── core.py            # transform(), pipeline(), internal helpers
```

## TODO-1 — Mock Data Transformation Module

A pure-function module for integration testing. Supports filtering, mapping, and type conversion via a declarative `Rule` API.

### Public API

| Export        | Description                          |
|---------------|--------------------------------------|
| `transform`   | Apply a list of `Rule`s to a dict    |
| `pipeline`    | Chain multiple rule lists into one   |
| `make_filter` | Builder for filter rules             |
| `make_map`    | Builder for map/renaming rules       |
| `make_convert`| Builder for type-conversion rules    |
| `Rule`        | Dataclass for a single transformation|
| `TransformStep` | Wrapper for a callable step       |
| `Pipeline`    | Composable step chain                |
