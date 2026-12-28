from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IReportRequest(IBillingSpec):
    """Report creation request specification."""

    report_type: str | None
    parameters: Mapping[str, Any] | None
