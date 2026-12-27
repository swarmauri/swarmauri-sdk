"""Exercise the plugin boundary using the repository Python environment."""

import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    NoEncryption,
    PrivateFormat,
)

PLUGIN = Path(__file__).resolve().parents[1]
ROOT = PLUGIN.parents[2]
SCRIPT = PLUGIN / "skills/sign-and-verify-images/scripts/provenance.py"


def run(*args, expected=0):
    process = subprocess.run(
        [sys.executable, "-I", SCRIPT, "--sdk-root", ROOT, *args],
        check=False,
        capture_output=True,
        text=True,
        timeout=90,
    )
    assert process.returncode == expected, (process.stdout, process.stderr)
    return json.loads(process.stdout)


def test_round_trip(monkeypatch):
    with TemporaryDirectory() as folder:
        pem = Path(folder) / "key.pem"
        output = Path(folder) / "bundle"
        image = ROOT / "assets/swarmauri_icon_small.png"
        key = Ed25519PrivateKey.generate()
        pin = sha256(key.public_key().public_bytes_raw()).hexdigest()
        pem.write_bytes(
            key.private_bytes(
                Encoding.PEM, PrivateFormat.PKCS8, NoEncryption()
            )
        )
        monkeypatch.setenv("IMAGE_SIGNING_KEY_PATH", str(pem))
        signed = run("sign", image, output)
        monkeypatch.delenv("IMAGE_SIGNING_KEY_PATH")
        assert signed["tool"] == "SignImageTool"
        assert signed["skill"] == "image-signing"
        assert signed["key_sha256"] == pin
        assert (
            run("sign", image, output, "--key", pem, expected=2)["status"]
            == "output_exists"
        )
        pem.unlink()
        args = [
            output / "signature.json",
            output / "public.ed25519",
            "--fingerprint",
        ]
        monkeypatch.setenv("IMAGE_TRUSTED_KEY_SHA256", pin)
        valid = run("verify", image, *args[:-1])
        assert valid["tool"] == "VerifyImageTool"
        assert valid["skill"] == "image-verification"
        assert valid["artifact_id"] == signed["artifact_id"]
        assert (
            run("verify", image, *args, "0" * 64, expected=2)["status"]
            == "untrusted_key"
        )
        other = ROOT / "assets/swarmauri_emblem.png"
        assert run("verify", other, *args, pin, expected=1) == {
            "status": "invalid",
            "skill": "image-verification",
            "tool": "VerifyImageTool",
        }
