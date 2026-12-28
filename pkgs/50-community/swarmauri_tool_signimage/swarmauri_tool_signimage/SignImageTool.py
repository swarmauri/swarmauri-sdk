"""Sign the bytes and configured metadata of a generated image."""

import asyncio
import json
from dataclasses import asdict
from hashlib import sha256
from threading import Lock
from typing import Any, Literal

from cryptography.hazmat.primitives.serialization import load_pem_private_key
from MediaSigner import MediaSigner, MediaVerifier
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    PrivateAttr,
    field_validator,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_standard.tools.Parameter import Parameter
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.crypto.enums import KeyUse
from swarmauri_imageartifact_default import ImageArtifact
from swarmauri_base.image_gens.keys import image_artifact_key
from swarmauri_core.key_providers.IKeyProvider import IKeyProvider
from swarmauri_signingrecords_default import Signature
from swarmauri_core.storage.IStorageAdapter import IStorageAdapter

_FORMAT = "JWSSigner"
_RESERVED = {
    "schema_version",
    "sha256",
    "artifact_id",
    "media_type",
    "byte_count",
    "provider",
    "model",
    "metadata",
}


def _json(value: Any) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode()


class ImageSigningConfig(BaseModel):
    """Configure the key reference and metadata as an application operator."""

    model_config = ConfigDict(frozen=True, extra="forbid")
    key_ref: str = Field(min_length=1, repr=False, exclude=True)
    algorithm: str = Field(min_length=1)
    metadata: dict[str, JsonValue] = Field(default_factory=dict)

    @field_validator("metadata")
    @classmethod
    def validate_metadata(
        cls, value: dict[str, JsonValue]
    ) -> dict[str, JsonValue]:
        """Check that the metadata can fit inside a versioned manifest."""
        if _RESERVED.intersection(value):
            raise ValueError("Signature metadata includes reserved fields")
        if len(_json(value)) > 8192:
            raise ValueError("Signature metadata exceeds 8 KiB")
        return value


async def verify_image_signature(
    image: bytes,
    signature_file: bytes,
    *,
    algorithm: str,
    verify_options: dict[str, Any],
    verifier: MediaVerifier | None = None,
) -> bool:
    """Verify the image and manifest with a trusted key and algorithm."""
    try:
        sidecar = json.loads(signature_file)
        manifest = sidecar["manifest"]
        if (
            manifest["schema_version"] != 1
            or manifest["sha256"] != sha256(image).hexdigest()
            or manifest["byte_count"] != len(image)
        ):
            return False
        signature = Signature(
            kid=None,
            version=None,
            format="jws-compact",
            mode="attached",
            alg=algorithm,
            artifact=sidecar["jws"].encode("ascii"),
            meta={"payload_kind": "envelope"},
        )
    except (ValueError, TypeError, KeyError, AttributeError):
        return False

    verifier = verifier if verifier is not None else MediaVerifier()
    return await verifier.verify_envelope(
        _FORMAT,
        manifest,
        [signature],
        canon="json",
        opts={**verify_options, "alg_allowlist": [algorithm]},
    )


@ComponentBase.register_type(ToolBase, "SignImageTool")
class SignImageTool(ToolBase):
    """Sign a published artifact in the application's storage scope."""

    type: Literal["SignImageTool"] = "SignImageTool"
    name: Literal["SignImageTool"] = "SignImageTool"
    description: str = "Sign a generated image by its artifact ID."
    storage: IStorageAdapter = Field(exclude=True)
    scope: str = Field(min_length=1, exclude=True)
    key_provider: IKeyProvider = Field(exclude=True)
    config: ImageSigningConfig = Field(exclude=True)
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="artifact_id",
                description="ID returned by GenerateImageTool.",
                input_type="string",
                required=True,
            )
        ]
    )
    _lock: Lock = PrivateAttr(default_factory=Lock)
    _signer: MediaSigner = PrivateAttr()

    def model_post_init(self, context: Any) -> None:
        self._signer = MediaSigner(key_provider=self.key_provider)
        if self.config.algorithm not in self._signer.supports(_FORMAT).get(
            "algs", ()
        ):
            raise ValueError("Unsupported JWS signing algorithm")

    def __call__(self, artifact_id: str) -> dict[str, str]:
        """Sign a visible image and return the signature reference."""
        try:
            self.require_published(artifact_id)
        except (ValueError, FileNotFoundError):
            return {"status": "artifact_unavailable"}
        try:
            return self.sign_staged(artifact_id)
        except Exception:
            return {"status": "signing_failed", "artifact_id": artifact_id}

    def require_published(self, artifact_id: str) -> str:
        """Resolve the storage key of a visible image in this scope."""
        key = image_artifact_key(self.scope, artifact_id)
        batch, _, _ = key.rpartition("/")
        if self.storage.get_blob(f"{batch}/published") != b"1":
            raise FileNotFoundError("Image batch is unpublished")
        return key

    def sign_staged(self, artifact_id: str) -> dict[str, str]:
        """Sign a stored image for an application-controlled publication."""
        with self._lock:
            return asyncio.run(self._sign(artifact_id))

    async def _sign(self, artifact_id: str) -> dict[str, str]:
        key = image_artifact_key(self.scope, artifact_id)
        artifact = ImageArtifact(
            **json.loads(self.storage.get_blob(f"{key}/artifact.json"))
        )
        if artifact.artifact_id != artifact_id:
            raise ValueError(
                "The stored record does not match the requested artifact"
            )
        image = self.storage.get_blob(f"{key}/image")
        if len(image) != artifact.byte_count:
            raise ValueError("The stored image does not match its record")

        if "://" in self.config.key_ref:
            ref = await self.key_provider.get_key_by_ref(
                self.config.key_ref, include_secret=True
            )
        else:
            ref = await self.key_provider.get_key(
                self.config.key_ref, include_secret=True
            )
        if KeyUse.SIGN not in ref.uses:
            raise ValueError("The key is not authorized for signing")
        metadata = ImageSigningConfig.validate_metadata(self.config.metadata)
        manifest = {
            "schema_version": 1,
            **asdict(artifact),
            "sha256": sha256(image).hexdigest(),
            "metadata": metadata,
        }
        signature_id = sha256(
            _json(
                {
                    "manifest": manifest,
                    "algorithm": self.config.algorithm,
                    "key_ref": self.config.key_ref,
                    "key_id": ref.kid,
                    "key_version": ref.version,
                }
            )
        ).hexdigest()
        signature_key = self._signature_key(key, signature_id)

        try:
            self.storage.get_blob(signature_key)
        except FileNotFoundError:
            material = ref.material
            if material is None:
                raise ValueError(
                    "The JWS backend requires local signing material"
                )

            signatures = await self._signer.sign_envelope(
                _FORMAT,
                self._jws_key(material),
                manifest,
                alg=self.config.algorithm,
                canon="json",
                opts={"kid": ref.kid},
            )
            if not signatures:
                raise ValueError("MediaSigner returned no signature")
            sidecar = {
                "manifest": manifest,
                "jws": signatures[0].artifact.decode("ascii"),
            }
            self.storage.put_blob(signature_key, _json(sidecar))
        return {
            "status": "signed",
            "artifact_id": artifact_id,
            "signature_id": signature_id,
        }

    def _jws_key(self, material: bytes | str) -> dict[str, Any]:
        # The JWS implementations use backend-specific key mappings.
        algorithm = self.config.algorithm
        if algorithm.startswith("HS"):
            return {"kind": "raw", "key": material}
        payload = material.encode() if isinstance(material, str) else material
        if algorithm == "EdDSA":
            if payload.startswith(b"-----BEGIN "):
                return {
                    "kind": "cryptography_obj",
                    "obj": load_pem_private_key(payload, password=None),
                }
            return {"kind": "raw_ed25519_sk", "bytes": payload}
        if algorithm.startswith(("RS", "PS")):
            return {"kind": "pem_priv", "data": payload}
        return {"kind": "pem", "data": payload}

    def read_signature(self, artifact_id: str, signature_id: str) -> bytes:
        """Read a signature file for a published image in this scope."""
        key = self.require_published(artifact_id)
        return self.storage.get_blob(self._signature_key(key, signature_id))

    @staticmethod
    def _signature_key(key: str, signature_id: str) -> str:
        if len(signature_id) != 64 or any(
            char not in "0123456789abcdef" for char in signature_id
        ):
            raise ValueError("Invalid image signature ID")
        return f"{key}/signatures/{signature_id}.json"
