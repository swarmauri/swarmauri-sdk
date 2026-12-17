"""Check local discovery, linked references and marketplace identity."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def load(file):
    return json.loads(file.read_text(encoding="utf-8"))


manifest = load(root / ".codex-plugin/plugin.json")
market = load(root.parents[1] / ".agents/plugins/marketplace.json")
assert root.name == manifest["name"] == "repo-review"
assert market["name"] == "swarmauri-sdk"
entries = [entry for entry in market["plugins"] if entry["name"] == manifest["name"]]
assert len(entries) == 1 and entries[0]["source"]["path"] == "./plugins/" + root.name
assert (
    load(root / manifest["mcpServers"])["mcpServers"][root.name]["command"]
    == "swarmauri-review-mcp"
)
skills = list((root / manifest["skills"]).glob("*/SKILL.md"))
assert len(skills) == 7
for file in skills:
    text = file.read_text(encoding="utf-8")
    assert text.splitlines()[1] == "name: " + file.parent.name
    for ref in re.findall(r"\]\(([^)]+)\)", text):
        assert (file.parent / ref).is_file()
print("Validated", len(skills), "skills and the local MCP launcher")
