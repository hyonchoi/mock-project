# TODO-1: Implement Mock Feature A — Data Transformation Module

## Overview

This TODO adds a simple data transformation module to the project.
The module provides core transformation functions for processing structured data.

## Goal

Build a reusable `transform` module that supports:
- Filtering records by field criteria
- Mapping/renaming fields
- Converting field types (e.g., string to int)
- Composing multiple transformations in a pipeline

## Scope

- Create `src/transform.py` with transformation functions
- Create `tests/test_transform.py` with unit tests
- Follow TDD: tests before implementation

## Constraints

- Keep it simple — no external dependencies beyond stdlib
- Type hints for all public functions
- Follow DRY, YAGNI principles
