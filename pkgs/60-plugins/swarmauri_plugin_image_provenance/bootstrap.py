"""Provision a dedicated Codex plugin runtime using uv on any supported OS."""

import json
import os
import subprocess
from pathlib import Path


def main():
    plugin = Path(__file__).resolve().parent
    meta = json.loads((plugin / ".codex-plugin/plugin.json").read_bytes())
    home = Path(
        os.environ.get("CODEX_HOME") or Path.home() / ".codex"
    ).resolve()
    runtime = home / "runtimes" / meta["name"] / meta["version"]
    python = runtime / (
        "Scripts/python.exe" if os.name == "nt" else "bin/python"
    )
    packages = [
        "swarmauri_tool_verifyimage",
        "swarmauri_skill_image_verification",
        "swarmauri_skill_image_signing",
        "swarmauri_storage_memory",
        "swarmauri_keyprovider_inmemory",
    ]
    sync = [
        "uv",
        "sync",
        "--directory",
        plugin.parents[1],
        "--python",
        "3.12",
        "--no-editable",
        "--no-dev",
    ]
    for package in packages:
        sync.extend(["--package", package])
    subprocess.run(
        sync,
        env=dict(os.environ, UV_PROJECT_ENVIRONMENT=str(runtime)),
        check=True,
    )
    subprocess.run(
        ["uv", "pip", "install", "--python", python, "mcp==1.30.0"], check=True
    )
    subprocess.run(["uv", "pip", "check", "--python", python], check=True)
    subprocess.run([python, "-I", plugin / "install.py"], check=True)


if __name__ == "__main__":
    main()
