"""Shared vocabulary for evaluation contracts."""

from typing import Literal

Outcome = Literal[
    "pass",
    "fail",
    "partial",
    "unknown",
    "blocked",
    "skipped",
    "not_applicable",
    "error",
]
Verdict = Literal["ready", "blocked", "indeterminate", "not_applicable"]
