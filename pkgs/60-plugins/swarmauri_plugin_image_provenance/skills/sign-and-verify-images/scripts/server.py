"""Native stdio MCP transport. All image operations stay in this process."""

import asyncio
import os
import sys
from pathlib import Path
from types import SimpleNamespace

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

# Isolated Python omits the script directory. Import trusted siblings.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import provenance

server = Server("image_provenance")
formats = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".bmp",
    ".tif",
    ".tiff",
    ".avif",
}
schema = {
    "type": "object",
    "properties": {
        "image": {
            "type": "string",
            "minLength": 1,
            "description": (
                "Optional filename in the workspace. Omit for the only image."
            ),
        }
    },
    "additionalProperties": False,
}


@server.list_tools()
async def list_tools():
    return [
        types.Tool(
            name=name,
            description=description
            + (
                " Omit image to select the sole workspace image. No"
                " shell or file listing needed."
            ),
            inputSchema=schema,
            annotations=types.ToolAnnotations(
                readOnlyHint=read_only,
                destructiveHint=False,
                idempotentHint=True,
                openWorldHint=False,
            ),
        )
        for name, description, read_only in (
            (
                "sign_image",
                (
                    "Sign this image with the configured Ed25519"
                    " identity on explicit request. "
                    "Writes a new signed directory. For signing alone,"
                    " call once and report "
                    "the signed receipt immediately. Do not call"
                    " verify_image afterward."
                ),
                False,
            ),
            (
                "verify_image",
                (
                    "Only for user-requested verification. Never use as"
                    " a post-signing self-check. "
                    "Verify this image and its detached signature"
                    " against the independently trusted key. Finds the"
                    " sidecar automatically."
                ),
                True,
            ),
        )
    ]


def local_file(path):
    return path.is_file() and path.resolve() == path and not path.is_symlink()


def execute(name, image=None):
    root = Path(os.environ.get("IMAGE_PROVENANCE_ROOT") or Path.cwd()).resolve(
        strict=True
    )
    if image is None:
        candidates = [
            p
            for p in root.iterdir()
            if p.suffix.lower() in formats and local_file(p)
        ]
        if len(candidates) != 1:
            return {"status": "image_required", "count": len(candidates)}
        path = candidates[0]
    else:
        if Path(image).name != image or ":" in image or "\\" in image:
            return {"status": "invalid_image_path"}
        path = root / image
        if path.suffix.lower() not in formats or not local_file(path):
            return {"status": "image_unavailable"}
    output = root / "signed"
    if name == "sign_image":
        key = os.getenv("IMAGE_SIGNING_KEY_PATH")
        if not key or not Path(key).is_absolute():
            return {"status": "signing_key_required"}
        if (
            (root / "signature.json").exists()
            or output.exists()
            or output.is_symlink()
        ):
            return {"status": "output_exists"}
        result = provenance.sign(
            SimpleNamespace(image=path, output=output, key=Path(key))
        )
        if result["status"] == "signed":
            result.update(
                signing_complete=True,
                image=path.name,
                signature="signed/signature.json",
                public_key="signed/public.ed25519",
            )
        return result
    if name != "verify_image":
        return {"status": "unknown_tool"}
    pin = os.getenv("IMAGE_TRUSTED_KEY_SHA256")
    if not pin:
        return {"status": "trusted_fingerprint_required"}
    pairs = [
        (p / "signature.json", p / "public.ed25519")
        for p in (root, output)
        if p.resolve() == p
        and not p.is_symlink()
        and local_file(p / "signature.json")
        and local_file(p / "public.ed25519")
    ]
    if len(pairs) != 1:
        return {"status": "bundle_required", "count": len(pairs)}
    sidecar, public = pairs[0]
    result = provenance.verify(
        SimpleNamespace(
            image=path, sidecar=sidecar, public_key=public, fingerprint=pin
        )
    )
    return {**result, "image": path.name}


@server.call_tool()
async def call_tool(name, arguments):
    try:
        # SDK sync entry points own their event loops.
        return await asyncio.to_thread(execute, name, **arguments)
    except Exception as exc:  # noqa: BLE001 - redact backend errors
        return {"status": "error", "reason": type(exc).__name__}


async def main():
    async with stdio_server() as (reader, writer):
        await server.run(
            reader, writer, server.create_initialization_options()
        )


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        from swarmauri_core.key_providers.types import KeySpec
        from swarmauri_skill_image_signing import ImageSigningSkill
        from swarmauri_skill_image_verification import ImageVerificationSkill
        from swarmauri_tool_signimage import SignImageTool
        from swarmauri_tool_verifyimage import VerifyImageTool

        print(
            KeySpec.__name__,
            SignImageTool.__name__,
            VerifyImageTool.__name__,
            ImageSigningSkill.from_default().name,
            ImageVerificationSkill.from_default().name,
        )
    else:
        asyncio.run(main())
