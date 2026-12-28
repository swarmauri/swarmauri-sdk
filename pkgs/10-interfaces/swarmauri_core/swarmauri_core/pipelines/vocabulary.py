"""Structural contracts for pipelines values."""

from typing import Literal, TypeAlias
from swarmauri_core.IEnumValue import IEnumValue

IPipelineStatusValue: TypeAlias = IEnumValue[
    str, Literal["pending", "running", "completed", "failed", "stopped"]
]
