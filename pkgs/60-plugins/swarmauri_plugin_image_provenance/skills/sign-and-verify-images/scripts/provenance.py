"""Codex binding for the SDK image skills. No network or key discovery."""

import argparse
import asyncio
import json
import mimetypes
import os
import sys
from hashlib import sha256
from pathlib import Path
from uuid import uuid4


def bind(skill, tool):
    workflow = skill.from_default()
    if workflow.allowed_tools != [tool.name]:
        raise RuntimeError("Unexpected skill tool declaration")
    return {"skill": workflow.name, "tool": tool.name}


def verify(args):
    from swarmauri_skill_image_verification import ImageVerificationSkill
    from swarmauri_tool_verifyimage import VerifyImageTool

    public = args.public_key.read_bytes()
    if sha256(public).hexdigest() != args.fingerprint.lower():
        return {"status": "untrusted_key"}
    tool = VerifyImageTool(
        image=args.image.read_bytes(),
        signature_file=args.sidecar.read_bytes(),
        public_key=public,
    )
    return {**bind(ImageVerificationSkill, tool), **tool()}


def sign(args):
    from dataclasses import asdict

    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey,
    )
    from cryptography.hazmat.primitives.serialization import (
        load_pem_private_key,
    )
    from swarmauri_imageartifact_default import ImageArtifact
    from swarmauri_base.image_gens.keys import image_artifact_key
    from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
    from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
    from swarmauri_keyspec_default import KeySpec
    from swarmauri_keyprovider_inmemory import InMemoryKeyProvider
    from swarmauri_skill_image_signing import ImageSigningSkill
    from swarmauri_storage_memory import MemoryStorageAdapter
    from swarmauri_tool_signimage import ImageSigningConfig, SignImageTool

    if args.output.exists():
        return {"status": "output_exists"}
    media = mimetypes.guess_type(args.image.name)[0]
    if not media or not media.startswith("image/"):
        raise ValueError("Expected image extension")
    image = args.image.read_bytes()
    private = load_pem_private_key(args.key.read_bytes(), password=None)
    if not isinstance(private, Ed25519PrivateKey):
        raise TypeError("Expected Ed25519")
    public = private.public_key().public_bytes_raw()
    provider = InMemoryKeyProvider()
    ref = asyncio.run(
        provider.import_key(
            KeySpec(
                klass=KeyClass.asymmetric,
                alg=KeyAlg.ED25519,
                uses=(KeyUse.SIGN, KeyUse.VERIFY),
                export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            ),
            private.private_bytes_raw(),
            public=public,
        )
    )
    store = MemoryStorageAdapter()
    scope = "image-provenance"
    artifact_id = f"{uuid4().hex}.{uuid4().hex}"
    record = ImageArtifact(artifact_id, media, len(image))
    prefix = image_artifact_key(scope, artifact_id)
    store.put_blob(prefix + "/image", image)
    store.put_blob(
        prefix + "/artifact.json", json.dumps(asdict(record)).encode()
    )
    store.put_blob(prefix.rpartition("/")[0] + "/published", b"1")
    tool = SignImageTool(
        storage=store,
        scope=scope,
        key_provider=provider,
        config=ImageSigningConfig(key_ref=ref.kid, algorithm="EdDSA"),
    )
    result = {**bind(ImageSigningSkill, tool), **tool(artifact_id)}
    if result["status"] == "signed":
        sidecar = tool.read_signature(artifact_id, result["signature_id"])
        args.output.mkdir()
        (args.output / "signature.json").write_bytes(sidecar)
        (args.output / "public.ed25519").write_bytes(public)
        result["key_sha256"] = sha256(public).hexdigest()
        (args.output / "receipt.json").write_text(
            json.dumps(result), encoding="utf8"
        )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdk-root", type=Path)
    commands = parser.add_subparsers(required=True)
    check = commands.add_parser("verify")
    check.add_argument("image", type=Path)
    check.add_argument("sidecar", type=Path)
    check.add_argument("public_key", type=Path)
    check.add_argument(
        "--fingerprint", default=os.getenv("IMAGE_TRUSTED_KEY_SHA256")
    )
    check.set_defaults(run=verify)
    create = commands.add_parser("sign")
    create.add_argument("image", type=Path)
    create.add_argument("output", type=Path)
    create.add_argument(
        "--key", type=Path, default=os.getenv("IMAGE_SIGNING_KEY_PATH")
    )
    create.set_defaults(run=sign)
    args = parser.parse_args()
    if args.run is verify and not args.fingerprint:
        parser.error("Provide --fingerprint or IMAGE_TRUSTED_KEY_SHA256")
    if args.run is sign and not args.key:
        parser.error("Provide --key or IMAGE_SIGNING_KEY_PATH")
    if args.sdk_root:
        pkgs = args.sdk_root.resolve(strict=True) / "pkgs"
        sys.path[:0] = [
            str(f.parent) for f in pkgs.glob("[012346]0-*/*/pyproject.toml")
        ]
    try:
        result = args.run(args)
    except (ImportError, OSError, ValueError, TypeError, RuntimeError) as exc:
        result = {"status": "error", "reason": type(exc).__name__}
    print(json.dumps(result))
    return {"verified": 0, "signed": 0, "invalid": 1}.get(result["status"], 2)


if __name__ == "__main__":
    raise SystemExit(main())
