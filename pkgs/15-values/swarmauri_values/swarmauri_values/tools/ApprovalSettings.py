"""Portable approval settings. The executor owns the callback."""

from pydantic import BaseModel, Field


class ApprovalSettings(BaseModel):
    require_approval: bool = False
    deny_without_callback: bool = True
    timeout: float | None = Field(default=None, gt=0)
