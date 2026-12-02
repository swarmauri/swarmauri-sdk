from swarmauri_tool_signimage import ImageSigningConfig


config = ImageSigningConfig(
    key_ref="image-key",
    algorithm="EdDSA",
    metadata={"issuer": "Studio", "purpose": "image generation"},
)
print(config.algorithm)
