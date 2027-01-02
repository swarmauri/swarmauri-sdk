"""ECDSA signing and verification through version-bound OpenBao Transit."""

from base64 import b64decode, b64encode
from collections.abc import Mapping, Sequence
from typing import Literal

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import (
    decode_dss_signature,
)
from pydantic import Field, HttpUrl, InstanceOf, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_values.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_core.signing import ISignature
from swarmauri_core.transports import IHttpClient
from swarmauri_values.signing import Signature


_PROFILES = {
    "ES256": (ec.SECP256R1, hashes.SHA256, "sha2-256"),
    "ES384": (ec.SECP384R1, hashes.SHA384, "sha2-384"),
    "ES512": (ec.SECP521R1, hashes.SHA512, "sha2-512"),
}


@ComponentBase.register_type(SigningBase, "OpenBaoSigner")
class OpenBaoSigner(SigningBase):
    """Pin one Transit EC key with an authenticated client."""

    type: Literal["OpenBaoSigner"] = "OpenBaoSigner"
    client: InstanceOf[IHttpClient] = Field(
        exclude=True, repr=False, frozen=True
    )
    vault: HttpUrl = Field(frozen=True)
    name: str = Field(pattern=r"^[a-zA-Z0-9_-]+$", frozen=True)
    algorithm: Literal["ES256", "ES384", "ES512"] = Field(
        default="ES256", frozen=True
    )
    version_number: int = Field(gt=0, strict=True, frozen=True)

    @field_validator("vault")
    @classmethod
    def _origin(cls, value: HttpUrl) -> HttpUrl:
        if (
            value.scheme != "https"
            or value.username
            or value.password
            or value.query is not None
            or value.fragment is not None
            or value.path != "/"
        ):
            raise ValueError("Use a dedicated HTTPS OpenBao origin")
        return value

    def supports(self) -> Mapping[str, tuple[str, ...]]:
        return {
            "algs": (self.algorithm,),
            "signs": ("bytes",),
            "verifies": ("bytes",),
            "features": ("detached_only",),
        }

    @property
    def _prefix(self) -> str:
        return f"vault:v{self.version_number}:"

    async def _request(
        self, operation: str, payload: bytes, **params: object
    ) -> dict:
        path = _PROFILES[self.algorithm][2]
        response = await self.client.arequest(
            "POST",
            f"{self.vault}v1/transit/{operation}/{self.name}/{path}",
            follow_redirects=False,
            json={
                "input": b64encode(payload).decode("ascii"),
                "marshaling_algorithm": "asn1",
                "prehashed": False,
                **params,
            },
        )
        response.raise_for_status()
        if response.status_code != 200:
            raise ValueError("Unexpected Transit status")
        data = response.json()["data"]
        if not isinstance(data, dict):
            raise ValueError("Invalid Transit response")
        return data

    async def sign_bytes(
        self,
        key: ICryptoKeyRef,
        payload: bytes,
        *,
        alg: str | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        """Sign with a pinned EC handle whose export policy is NONE."""
        if (
            key.kid != self.name
            or type(key.version) is not int
            or key.version != self.version_number
            or key.key_type != KeyType.EC
            or KeyUse.SIGN not in key.uses
            or key.export_policy != ExportPolicy.NONE
            or key.material is not None
            or alg != self.algorithm
            or opts
        ):
            raise ValueError("Unexpected key or signing parameters")
        public = None
        curve, digest, _ = _PROFILES[self.algorithm]
        if key.public is not None:
            raw = (
                key.public.encode("ascii")
                if isinstance(key.public, str)
                else key.public
            )
            public = (
                serialization.load_pem_public_key(raw)
                if raw.startswith(b"-----")
                else serialization.load_der_public_key(raw)
            )
            if not isinstance(
                public, ec.EllipticCurvePublicKey
            ) or not isinstance(public.curve, curve):
                raise ValueError(
                    "Signing algorithm does not match the pinned curve"
                )
        data = await self._request(
            "sign", payload, key_version=self.version_number
        )
        value = data.get("signature")
        if not isinstance(value, str) or not value.startswith(self._prefix):
            raise ValueError("Unexpected signing key version")
        der = b64decode(value[len(self._prefix) :], validate=True)
        decode_dss_signature(der)
        if public is not None:
            public.verify(der, payload, ec.ECDSA(digest()))
        return [Signature(key.kid, key.version, "DER", "detached", alg, der)]

    async def verify_bytes(
        self,
        payload: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        """Verify a detached signature with the pinned key version."""
        if opts or require:
            raise ValueError("Unsupported verification policy")
        if len(signatures) != 1:
            return False
        sig = signatures[0]
        if (sig.kid, sig.version, sig.format, sig.mode, sig.alg) != (
            self.name,
            self.version_number,
            "DER",
            "detached",
            self.algorithm,
        ):
            return False
        try:
            decode_dss_signature(sig.artifact)
        except ValueError:
            return False
        value = self._prefix + b64encode(sig.artifact).decode("ascii")
        data = await self._request("verify", payload, signature=value)
        return data.get("valid") is True
