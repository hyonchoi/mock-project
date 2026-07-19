# CSO Security Review — TODO-1: Mock Data Transformation Module

**Reviewer:** CSO (Automated Security Audit)
**Date:** 2026-07-19
**Scope:** `src/transform/` — types.py, builders.py, core.py, __init__.py
**Branch:** feat/autoplan-todo1

---

## Executive Summary

**Overall Risk: LOW**

This is a pure, stateless data-transformation library with no I/O, no serialization, and no external dependencies. The attack surface is minimal. Three findings are documented below — none are exploitable in current usage, but two represent latent risks if the API is extended or exposed to untrusted rule definitions.

---

## Findings

### F-1: Type coercion in filter comparison (LOW)

**File:** `src/transform/core.py:20`

```python
if val == rule.condition or str(val) == rule.condition:
```

**Description:** The fallback `str(val) == rule.condition` enables string-based equality that can produce unintuitive matches. For example, `str(True)` is `"True"`, which would match the literal string `"True"` even if the intent was numeric comparison.

**Impact:** Logic error — a filter intended to reject a boolean `True` value could be bypassed if the condition is the string `"True"`. Not a direct security vulnerability but a correctness flaw that could weaken data-gating logic in downstream pipelines.

**Recommendation:** Add a type-aware comparison path. If `val` is `bool`, compare directly without the `str()` fallback. Or document that `condition` is always a string and callers must pass `str(expected_value)`.

**Status:** Note only — does not require immediate fix for a mock module.

---

### F-2: Arbitrary callable injection via TransformStep (MEDIUM — latent)

**File:** `src/transform/types.py:17`

```python
@dataclass
class TransformStep:
    fn: Callable[[dict], dict]
```

**Description:** `TransformStep.fn` accepts an arbitrary callable. If a future integration constructs `TransformStep` instances from user-controlled input (e.g., deserialized JSON, API payload), an attacker could inject arbitrary Python code execution through `Pipeline.__call__`.

**Impact:** Code execution if `TransformStep` objects are ever constructed from untrusted sources. Currently NOT exploitable — `pipeline()` and `transform()` both require callers to pass Python objects directly, and there is no deserialization path in this module.

**Recommendation:** If this API is ever exposed to external configuration:
- Restrict `fn` to a whitelist of known-safe functions.
- Never deserialize `TransformStep` from untrusted input.
- Add a `__reduce__` guard to prevent pickling of `TransformStep`.

**Status:** No action required for current scope. Documented for future reference.

---

### F-3: Error messages leak internal schema details (LOW)

**Files:** `src/transform/core.py:40,43`, `src/transform/core.py:64`

```python
raise TypeError(f"Unknown target_type: {rule.target_type}")
raise TypeError(f"Cannot convert {rule.field} to {rule.target_type}: {e}")
raise ValueError(f"Unknown rule kind: {rule.kind}")
```

**Description:** Exception messages expose internal field names, type names, and rule kinds. If exceptions propagate to an HTTP response surface, they aid an attacker in reverse-engineering the data schema.

**Impact:** Information disclosure — low severity. An attacker who can trigger exceptions learns valid field names and target types.

**Recommendation:** In production, catch and re-raise with sanitized messages at the integration boundary. Log full details server-side only.

**Status:** Note only — acceptable for a library module.

---

## Positive Security Properties

The following were verified and found to be secure:

| Property | Status | Notes |
|---|---|---|
| No file/network I/O | PASS | Pure computation only |
| No serialization/deserialization | PASS | No pickle, json.loads, eval, or exec |
| No subprocess execution | PASS | No os.system, subprocess, or similar |
| Input type validation | PASS | `validate()` rejects non-dict input |
| No mutation of caller's data | PASS | `Pipeline.__call__` uses `dict(data)` copy (fixed in code review) |
| No hardcoded secrets/credentials | PASS | None found |
| No dependency injection vectors | PASS | Only stdlib imports |
| Bounded conversion types | PASS | `_apply_convert` restricts to `str`, `int`, `float`, `bool` |
| No recursive input processing | PASS | No nested dict traversal that could cause stack overflow |
| __init__.py surface area | PASS | Explicit `__all__` limits public API |

---

## Threat Model

Assumed threat: Attacker can control the `data` dict passed to `transform()` or `Pipeline.__call__()`. Cannot control `rules` or `steps` (those are developer-defined).

Under this model:
- **No exploitable vulnerabilities found.** The worst outcome from malicious `data` is a `TypeError` (DoS via exception), which is application-level and trivial to handle.
- If the attacker could also control `rules`, F-2 becomes relevant (code execution via `TransformStep.fn`).

---

## Verdict

**APPROVED** — No blocking security issues. The module is safe for its intended use as an internal data transformation library.

Findings F-1, F-2, and F-3 are documented for awareness and future-proofing. None require immediate remediation.

---

*Review completed as part of the autoplan pipeline, Phase 6.1 (CSO Security Review).*
