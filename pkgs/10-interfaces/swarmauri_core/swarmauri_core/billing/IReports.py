"""Reporting interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping

from .IReportRequest import IReportRequest


class IReports(ABC):
    """Operations for generating reports."""

    @abstractmethod
    def create_report(
        self, req: IReportRequest, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a report generation job."""
