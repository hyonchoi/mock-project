from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable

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
        result = dict(data)  # avoid mutating the caller's dict
        for step in self.steps:
            result = step.fn(result)
        return result
