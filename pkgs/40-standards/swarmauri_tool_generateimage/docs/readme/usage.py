from pathlib import Path

from swarmauri_core.image_gens.types import image_artifact_key
from swarmauri_tool_generateimage import GenerateImageTool


def export_pngs(
    tool: GenerateImageTool, prompt: str, destination: Path
) -> list[Path]:
    destination.mkdir(parents=True, exist_ok=True)
    paths = []
    for artifact in tool(prompt)["artifacts"]:
        if artifact["media_type"] != "image/png":
            continue
        artifact_id = artifact["artifact_id"]
        key = image_artifact_key(tool.scope, artifact_id)
        path = destination / f"{artifact_id}.png"
        path.write_bytes(tool.storage.get_blob(f"{key}/image"))
        paths.append(path)
    return paths
