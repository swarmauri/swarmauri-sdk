"""DigiCert Device Trust Manager policy-bound EST enrollment."""

from typing import Literal
from pydantic import Field, HttpUrl, model_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertificateEnrollmentBase
from swarmauri_certservice_est import EstCertService


@ComponentBase.register_type(CertificateEnrollmentBase, "DigiCertCertService")
class DigiCertCertService(EstCertService):
    """Use a dedicated authenticated transport for the selected DTM policy."""

    type: Literal["DigiCertCertService"] = "DigiCertCertService"
    origin: HttpUrl = Field(
        default="https://devtm.one.digicert.com",
        validate_default=True,
        frozen=True,
    )
    label: str = Field(
        pattern=r"^IOT_[a-zA-Z0-9_-]+$", max_length=128, frozen=True
    )
    device_group: str | None = Field(
        None, pattern=r"^[a-zA-Z0-9_-]+$", max_length=128, frozen=True
    )

    @model_validator(mode="after")
    def _policy(self):
        if str(self.origin) not in {
            "https://devtm.one.digicert.com/",
            "https://clientauth.devtm.one.digicert.com/",
        }:
            raise ValueError(
                "Expected DigiCert DTM passcode or clientauth origin"
            )
        return self

    def _reference_scope(self, op):
        return self._endpoint(op).encode() + b"|"

    def _endpoint(self, op):
        prefix = (
            f"{self.origin}.well-known/est/devicetrustmanager/{self.label}"
        )
        if self.device_group:
            prefix += f"/device-group/{self.device_group}"
        return f"{prefix}/{op}"
