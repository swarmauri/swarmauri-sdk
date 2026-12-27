# Image Provenance

Use the Codex plugin ID `image-provenance` from the `swarmauri-sdk` marketplace. The SDK signing and verification tools live in `pkgs/40-standards`.

Codex calls the local image_provenance MCP server over stdio. Its sign_image
and verify_image tools load the SDK skills and run SignImageTool and
VerifyImageTool in the server process. Neither operation starts a shell,
requires PowerShell or falls back to the CLI.

## Install or upgrade

Use a trusted SDK checkout, Python, uv and the Codex CLI. Register this
checkout once from the repository root, then run the bootstrap script.

~~~text
codex plugin marketplace add .
python pkgs/60-plugins/swarmauri_plugin_image_provenance/bootstrap.py
~~~

Bootstrap provisions a dedicated Python 3.12 environment in the Codex home
under runtimes/image-provenance/<version>. It installs the SDK
packages and MCP, checks dependencies, then runs install.py to bind the
installed MCP configuration to that interpreter and server script.
Run bootstrap again after a marketplace refresh replaces those local paths.
With a prepared runtime you can run install.py directly using its Python.
Start a fresh Codex session after installation.

## Session setup

Supply settings in the trusted environment of the process starting Codex.
Restart the host after changing them. Keep private keys and trust settings
outside the image folder and out of chat.

* IMAGE_PROVENANCE_ROOT selects the image directory. It defaults to the
  server working directory. Use an absolute path for an explicit workspace.
* For signing, set IMAGE_SIGNING_KEY_PATH to an authorized absolute path
  to a restricted, unencrypted Ed25519 PKCS8 PEM file.
* For verification, set IMAGE_TRUSTED_KEY_SHA256 to the 64 hexadecimal
  digits of the SHA-256 digest of the raw 32-byte public key. Obtain it
  independently from a trusted channel. Never trust a pin from the bundle.

Ask "sign this image" or "verify this image" with one image in the directory.
Both tools accept an optional image basename for multiple images. A signing-only
request ends with the signed receipt. Verification requires a separate request
or an explicit request for both operations. Signing
creates signed/signature.json, signed/public.ed25519 and signed/receipt.json
and preserves the original. Existing output directories are refused.
Deliver the original, signature.json and public.ed25519 together. Verification
expects exactly one pair of sidecars beside the image or in signed/.

Only verified indicates a successful check of the pinned key, EdDSA JWS,
manifest, byte length and digest. An invalid result fails validation and
untrusted_key indicates a key mismatch. Missing trust settings prevent
verification. These checks establish integrity under the pinned key.
They cannot identify a person or establish the truth of the depicted scene.
The extension provides the media type. Pixels are not decoded.

## Standalone CLI

Use the runtime interpreter printed by the installer in place of python.
From the repository root, with the same environment settings, run either
command independently.

~~~text
python -I pkgs/60-plugins/swarmauri_plugin_image_provenance/skills/sign-and-verify-images/scripts/provenance.py sign photo.png signed
python -I pkgs/60-plugins/swarmauri_plugin_image_provenance/skills/sign-and-verify-images/scripts/provenance.py verify photo.png signed/signature.json signed/public.ed25519
~~~

Explicit --key and --fingerprint arguments override the corresponding
environment settings. Exit 0 means signed or verified, 1 means invalid,
and 2 indicates an input, trust or execution error.
