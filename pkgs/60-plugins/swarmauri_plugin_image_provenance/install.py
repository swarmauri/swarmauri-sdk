"""Install the plugin and bind this interpreter to its MCP server."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    plugin = Path(__file__).resolve().parent
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    cli = shutil.which("codex")
    if not cli:
        raise SystemExit("Install the Codex CLI first.")
    manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_bytes())
    name = manifest["name"]
    version = manifest["version"]
    target = home / "plugins/cache/swarmauri-sdk" / name / version
    script = Path("skills/sign-and-verify-images/scripts/server.py")
    subprocess.run(
        [sys.executable, "-I", "-B", plugin / script, "--check"], check=True
    )
    subprocess.run([cli, "plugin", "add", name + "@swarmauri-sdk"], check=True)
    for path in (
        script,
        script.with_name("provenance.py"),
        Path("skills/sign-and-verify-images/SKILL.md"),
    ):
        if (plugin / path).read_bytes() != (target / path).read_bytes():
            raise SystemExit(
                "Installed files differ from the local marketplace source."
            )
    descriptor = json.loads((plugin / ".mcp.json").read_bytes())
    server = descriptor["mcpServers"]["image_provenance"]
    server["command"] = sys.executable
    server["args"][-1] = str(target / script)
    config = target / ".mcp.json"
    temporary = config.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(descriptor, indent=2) + "\n", encoding="utf8"
    )
    temporary.replace(config)
    print("MCP interpreter:", sys.executable)


if __name__ == "__main__":
    main()
