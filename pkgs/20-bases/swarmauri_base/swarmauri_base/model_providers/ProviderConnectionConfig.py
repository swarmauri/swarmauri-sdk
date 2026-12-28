"""Resolved connection data passed from a provider to a transport."""

from swarmauri_values.model_providers import (
    ProviderConnectionConfig as Endpoint,
)


from typing import Any, Literal
from urllib.parse import urlencode

from pydantic import BaseModel, ConfigDict, Field


class ResolvedProviderConnection(BaseModel):
    """Bind an endpoint to local credentials and transport options."""

    endpoint: str | None = Field(default=None, exclude=True, repr=False)
    headers: dict[str, str] = Field(
        default_factory=dict, exclude=True, repr=False
    )
    query: dict[str, str] = Field(
        default_factory=dict, exclude=True, repr=False
    )
    transport_options: dict[str, Any] = Field(
        default_factory=dict, exclude=True, repr=False
    )
    auth_context: Any = Field(default=None, exclude=True, repr=False)
    type: Literal["ProviderConnectionConfig"] = "ProviderConnectionConfig"
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def portable(self) -> Endpoint:
        return Endpoint(endpoint=self.endpoint)

    def resolved_url(self) -> str:
        """Return the endpoint with its encoded query string."""
        if self.endpoint is None:
            raise ValueError("Provider connection has no endpoint")
        if not self.query:
            return self.endpoint
        separator = "&" if "?" in self.endpoint else "?"
        return f"{self.endpoint}{separator}{urlencode(self.query)}"


# Compatibility for existing imports and positional callers.
ProviderConnectionConfig = ResolvedProviderConnection
