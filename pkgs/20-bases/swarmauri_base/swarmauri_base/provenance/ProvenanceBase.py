"""Shared provenance policy and manifest validation."""

import json
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_core.provenance import IProvenance, IProvenanceManifest
from swarmauri_core.crypto import ICryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyUse


@ComponentBase.register_model()
class ProvenanceBase(IProvenance, ComponentBase):
    resource: str = ResourceTypes.PROVENANCE.value
    type: Literal["ProvenanceBase"] = "ProvenanceBase"

    def signing_material(
        self, manifest: IProvenanceManifest, key: KeyRef
    ) -> bytes:
        if manifest.format != self.supports().format:
            raise ValueError("Manifest belongs to another provider")
        if KeyUse.SIGN not in key.uses or not key.material:
            raise ValueError(
                "A local signing key authorized for signing is required"
            )
        return (
            key.material.encode()
            if isinstance(key.material, str)
            else key.material
        )

    @staticmethod
    def encode(value: object) -> bytes:
        return json.dumps(
            value, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode()

    @staticmethod
    def decode(data: bytes) -> dict:
        """Reject ambiguous JSON before interpreting any unsigned fields."""

        def unique(pairs):
            result = {}
            for k, v in pairs:
                if k in result:
                    raise ValueError("Duplicate JSON member")
                result[k] = v
            return result

        obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
        if not isinstance(obj, dict):
            raise ValueError("Expected a JSON object")
        ProvenanceBase.encode(obj)
        return obj
