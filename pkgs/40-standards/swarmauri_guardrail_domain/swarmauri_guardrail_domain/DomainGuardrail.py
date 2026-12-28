import re
from collections.abc import Mapping
from typing import Literal
from urllib.parse import urlsplit

from pydantic import Field, StrictStr, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


def _host(value):
    host = value.removesuffix(".").encode("idna").decode("ascii").lower()
    if (
        not host
        or len(host) > 253
        or not all(
            re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
            for label in host.split(".")
        )
    ):
        raise ValueError("Invalid domain")
    return host


@ComponentBase.register_type(GuardrailBase, "DomainGuardrail")
class DomainGuardrail(GuardrailBase):
    """Check HTTP destinations against a domain allowlist."""

    type: Literal["DomainGuardrail"] = "DomainGuardrail"

    allowed_domains: frozenset[StrictStr] = Field(min_length=1, frozen=True)
    include_subdomains: bool = Field(default=False, strict=True)
    argument: str = "url"

    @field_validator("allowed_domains")
    @classmethod
    def normalize(cls, values):
        return frozenset(_host(v) for v in values)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        data = context.input
        raw = data.get(self.argument) if isinstance(data, Mapping) else data
        denied = GuardrailResult(False, "Invalid or unapproved domain")
        if (
            not isinstance(raw, str)
            or "\\" in raw
            or any(ord(ch) <= 32 for ch in raw)
        ):
            return denied
        try:
            url = urlsplit(raw)
            if (
                url.scheme not in ("http", "https")
                or url.username is not None
                or not url.hostname
                or url.port == 0
            ):
                return denied
            host = _host(url.hostname)
        except ValueError:
            return denied
        if host in self.allowed_domains or (
            self.include_subdomains
            and any(
                host.endswith("." + domain) for domain in self.allowed_domains
            )
        ):
            return GuardrailResult(True)
        return denied
