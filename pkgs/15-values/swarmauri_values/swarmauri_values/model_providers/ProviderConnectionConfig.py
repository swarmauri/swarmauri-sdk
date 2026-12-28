from urllib.parse import urlsplit
from pydantic import BaseModel, ConfigDict, field_validator


class ProviderConnectionConfig(BaseModel):
    """Only an endpoint. Keep transport credentials with the provider."""

    model_config = ConfigDict(extra="forbid", frozen=True)
    endpoint: str | None = None

    @field_validator("endpoint")
    @classmethod
    def check_endpoint(cls, value):
        if value is not None:
            parts = urlsplit(value)
            if parts.username is not None or parts.query or parts.fragment:
                raise ValueError(
                    "Endpoint cannot carry credentials, query or fragment"
                )
        return value
