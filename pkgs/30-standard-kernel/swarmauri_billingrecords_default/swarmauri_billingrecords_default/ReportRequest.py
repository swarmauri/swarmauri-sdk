from typing import Literal

from swarmauri_base.billing import ReportRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ReportRequestBase, "ReportRequest")
class ReportRequest(ReportRequestBase):
    """Report creation request specification."""

    type: Literal["ReportRequest"] = "ReportRequest"
