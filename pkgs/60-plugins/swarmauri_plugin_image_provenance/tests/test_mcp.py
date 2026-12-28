"""Exercise the native stdio boundary with the Python MCP client."""

import asyncio
import hashlib
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    NoEncryption,
    PrivateFormat,
)
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = (
    Path(__file__).resolve().parents[1]
    / "skills/sign-and-verify-images/scripts/server.py"
)


class TestProvenanceMCP(unittest.TestCase):
    def test_native_stdio(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            image = root / "example.png"
            image.write_bytes(
                (
                    SERVER.parents[6] / "assets/swarmauri_icon_small.png"
                ).read_bytes()
            )
            key = Ed25519PrivateKey.generate()
            pem = root / "demo.pem"
            pem.write_bytes(
                key.private_bytes(
                    Encoding.PEM, PrivateFormat.PKCS8, NoEncryption()
                )
            )
            pin = hashlib.sha256(
                key.public_key().public_bytes_raw()
            ).hexdigest()
            asyncio.run(self.round_trip(root, image, pem, pin))

    async def round_trip(self, root, image, pem, pin):
        params = StdioServerParameters(
            command=sys.executable,
            args=["-I", "-B", str(SERVER)],
            cwd=str(root),
            env={
                "IMAGE_SIGNING_KEY_PATH": str(pem),
                "IMAGE_TRUSTED_KEY_SHA256": pin,
            },
        )
        async with (
            stdio_client(params) as streams,
            ClientSession(*streams) as client,
        ):
            await client.initialize()
            tools = {t.name: t for t in (await client.list_tools()).tools}
            self.assertEqual(set(tools), {"sign_image", "verify_image"})
            self.assertTrue(tools["verify_image"].annotations.readOnlyHint)
            self.assertFalse(tools["sign_image"].annotations.readOnlyHint)
            self.assertIn(
                "Do not call verify_image", tools["sign_image"].description
            )
            self.assertIn(
                "user-requested verification",
                tools["verify_image"].description,
            )

            async def invoke(name, **kwargs):
                result = await client.call_tool(name, kwargs)
                self.assertFalse(result.isError, result.content)
                return result.structuredContent

            self.assertTrue(
                (
                    await client.call_tool("sign_image", {"key": "override"})
                ).isError
            )
            self.assertEqual(
                (await invoke("verify_image", image="../other.png"))["status"],
                "invalid_image_path",
            )
            other = root / "other.png"
            other.write_bytes(image.read_bytes())
            self.assertEqual(
                (await invoke("sign_image"))["status"], "image_required"
            )
            other.unlink()
            signed = await invoke("sign_image")
            self.assertEqual(signed["status"], "signed")
            self.assertTrue(signed["signing_complete"])
            pem.unlink()
            self.assertEqual(
                (await invoke("sign_image"))["status"], "output_exists"
            )
            verified = await invoke("verify_image", image=image.name)
            self.assertEqual(verified["status"], "verified")
            self.assertEqual(verified["artifact_id"], signed["artifact_id"])
            image.write_bytes(image.read_bytes() + b"!")
            self.assertEqual(
                (await invoke("verify_image"))["status"], "invalid"
            )
            (root / "signed/public.ed25519").write_bytes(bytes(32))
            self.assertEqual(
                (await invoke("verify_image"))["status"], "untrusted_key"
            )


if __name__ == "__main__":
    unittest.main()
