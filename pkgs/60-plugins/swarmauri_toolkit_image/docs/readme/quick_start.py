from swarmauri_tool_generateimage import GenerateImageTool
from swarmauri_tool_signimage import ImageSigningConfig, SignImageTool
from swarmauri_toolkit_image import ImageToolkit


def configure(image_model, storage, key_provider, *, scope, key_ref):
    generate = GenerateImageTool(
        model=image_model, storage=storage, scope=scope
    )
    sign = SignImageTool(
        storage=storage,
        scope=scope,
        key_provider=key_provider,
        config=ImageSigningConfig(
            key_ref=key_ref, algorithm="EdDSA", metadata={"issuer": "Studio"}
        ),
    )
    return ImageToolkit(
        generate_tool=generate, sign_tool=sign, signing_policy="always"
    )
