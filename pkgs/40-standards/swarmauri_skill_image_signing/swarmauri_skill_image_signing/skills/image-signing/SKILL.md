---
name: image-signing
description: Sign generated images using the configured image signing policy.
allowed-tools: SignImageTool
metadata:
  triggers: "sign, signed, signing, signature, signatures, provenance, image-signing"
---
For a request to sign an image, call SignImageTool with the artifact ID returned by GenerateImageTool or supplied by the user. In automatic signing mode, generation can already return signature IDs. Report the recorded signing result and avoid signing an already signed result again. If the tool reports an unavailable artifact or a signing failure, say so.
