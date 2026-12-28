"""Universal signature record supporting attached and detached modes."""

from typing import Any, Literal, Self
from collections.abc import Sequence, Iterator
from typing import Mapping as TypingMapping
from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.signing import ISignature
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, domain_fields, identity


@ComponentBase.register_model()
class SignatureBase(ISignature, ComponentBase):
    """Universal signature record supporting attached and detached modes."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["SignatureBase"] = "SignatureBase"
    resource: Literal["Signature"] = ResourceTypes.SIGNATURE.value
    kid: str | None
    version: int | None = Field(...)
    format: str
    mode: str
    alg: str
    artifact: bytes | str
    hash_alg: str | None = None
    cert_chain_der: Sequence[bytes] | None = None
    headers: TypingMapping[str, Any] | None = None
    meta: TypingMapping[str, Any] | None = None
    ts: float | None = None
    sig: bytes | str | None = Field(default=None, repr=False)
    chain: object | None = Field(default=None, repr=False)

    def __init__(self, *args, **data):
        bind_fields(ISignature, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "version": self.version,
            "format": self.format,
            "mode": self.mode,
            "alg": self.alg,
            "artifact": self.artifact,
            "hash_alg": self.hash_alg,
            "cert_chain_der": self.cert_chain_der,
            "headers": self.headers,
            "meta": self.meta,
            "ts": self.ts,
            "sig": self.sig,
            "chain": self.chain,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ISignature, self
        ) == identity(ISignature, other)

    def __hash__(self):
        return hash(identity(ISignature, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if self.sig is None and self.mode == "detached":
            object.__setattr__(self, "sig", self.artifact)
        if self.chain is None and self.cert_chain_der:
            chain_value: object
            if len(self.cert_chain_der) == 1:
                chain_value = self.cert_chain_der[0]
            else:
                chain_value = tuple(self.cert_chain_der)
            object.__setattr__(self, "chain", chain_value)
        return self

    def __getitem__(self, k: str) -> object:
        if k not in domain_fields(ISignature):
            raise KeyError(k)
        return getattr(self, k)

    def __iter__(self) -> Iterator[str]:
        return iter(
            (
                "kid",
                "version",
                "format",
                "mode",
                "alg",
                "artifact",
                "hash_alg",
                "cert_chain_der",
                "headers",
                "meta",
                "ts",
                "sig",
                "chain",
            )
        )

    def __len__(self) -> int:
        return 13
