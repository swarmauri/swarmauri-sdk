from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IReportRequest

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class ReportRequestBase(IReportRequest, ComponentBase):
    """Report creation request specification."""

    type: Literal["ReportRequestBase"] = "ReportRequestBase"
    resource: Literal["ReportRequest"] = (
        ResourceTypes.BILLING_REPORT_REQUEST.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "report_type",
        "parameters",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    report_type: str | None = Field(
        default=None, description="Provider-specific report type identifier"
    )
    parameters: Mapping[str, Any] | None = Field(
        default=None, description="Additional provider parameters"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
