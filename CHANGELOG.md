# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

### Added
- **Data Transformation Module** (`src/transform.py`)
  - `filter_by(data, field, value)` — Filter records where a field equals a value
  - `map_fields(data, field_map)` — Rename fields according to a mapping (old_name → new_name)
  - `convert_type(data, field, target_type)` — Convert field values to a target type
  - `pipeline(data, *transforms)` — Compose and apply a sequence of transformations
  - `make_filter(field, value)` — Factory for filter transformation functions
  - `make_map(field_map)` — Factory for field mapping transformation functions
  - `make_convert(field, target_type)` — Factory for type conversion transformation functions

### Added
- **Test suite** (`tests/test_transform.py`) — 10 tests covering all transformation functions and composition via pipeline

### Added
- **Pipeline review artifacts** (`docs/pipeline/`)
  - `TODO-1-plan.md` — High-level plan for data transformation module
  - `TODO-1-impl-plan.md` — Implementation plan (superpowers format, 6 TDD tasks)
  - `ceo-review.md` — CEO review (score: 7.5/10)
  - `design-review.md` — Design review (score: 8.6/10)
  - `eng-review.md` — Engineering review (score: 8.4/10)
  - `dx-review.md` — Developer Experience review (score: 8.4/10)
  - `cso-security-review.md` — CSO Security review (status: FAILED — remediation required)

### Added
- **Security audit** (`security_audit_test.py`) — Automated dynamic security analysis script

### Security
- **CRITICAL**: Arbitrary code execution via `convert_type()` accepting any callable as `target_type` (CWE-78)
- **CRITICAL**: Silent data loss in `map_fields()` on destination key collisions (CWE-459)
- **HIGH**: `pipeline()` returns identity reference when no transforms given — unsafe mutation risk (CWE-466)
- **MEDIUM**: `filter_by()` returns original record references instead of copies (CWE-466)
- **MEDIUM**: No input validation across all functions (CWE-20)
