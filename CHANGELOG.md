# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- **TODO-1: Mock data transformation module** — New `src/transform/` package providing pure-function data transformations for integration testing.
  - `Rule` and `TransformStep` dataclasses for declarative transformation rules.
  - `Pipeline` class for chaining multiple `transform()` calls.
  - Builder helpers: `make_filter`, `make_map`, `make_convert`.
  - Public API: `transform()`, `pipeline()`, builders, and types (re-exported from `__init__.py`).
  - Type-coercion fix: `_apply_filter` now compares `str(val)` against string conditions so numeric values are not silently skipped.
  - Defensive copy: `Pipeline.__call__` clones input dict to avoid mutating the caller's data.

### Security Review
- CSO security review: **APPROVED** — 3 low-severity findings documented.
  - F-1: Type coercion edge case (mitigated by fix above).
  - F-2: Latent callable injection risk if API is exposed externally (no current external exposure).
  - F-3: Info leakage in error messages (low severity, acceptable for internal tooling).
