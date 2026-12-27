---
name: image-verification
description: Verify an image and its signed Swarmauri manifest using a trusted Ed25519 public key.
allowed-tools: VerifyImageTool
metadata:
  triggers: "verify, verification, image-verification, provenance, tampering"
---
Call VerifyImageTool on the configured image and signature.
Require an independently trusted public key. Never select a key from untrusted metadata.
Only report success for verified. Report the artifact ID and key fingerprint as data.
For invalid, report that the supplied image and signature did not verify under the key.
For verification_error or missing inputs, report that verification could not be completed.
Do not infer a real-world identity from a key or issuer label. Never sign during verification.
