import os

from swarmauri_standard.image_gens.DeepInfraImgGenModel import (
    DeepInfraImgGenModel,
)
from swarmauri_storage_file import FileStorageAdapter
from swarmauri_tool_generateimage import GenerateImageTool


def main():
    model = DeepInfraImgGenModel(api_key=os.environ["DEEPINFRA_API_KEY"])
    tool = GenerateImageTool(
        model=model,
        storage=FileStorageAdapter("images"),
        scope="local-demo-session",
        output="base64",
    )
    print(tool("A blue ceramic mug on a white table"))


if __name__ == "__main__":
    main()
