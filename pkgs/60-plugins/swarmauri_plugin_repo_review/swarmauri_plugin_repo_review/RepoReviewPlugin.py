"""Read-only discovery and explicit export of the packaged Codex plugin."""

import argparse
import json
import re
import shutil
from importlib.resources import files
from pathlib import Path


class RepoReviewPlugin:
    root = Path(str(files(__package__).joinpath("repo-review")))

    @property
    def manifest(self):
        return json.loads(
            (self.root / ".codex-plugin/plugin.json").read_text(
                encoding="utf-8"
            )
        )

    @property
    def version(self):
        return self.manifest["version"]

    def skills(self):
        return sorted(
            p.parent.name for p in self.root.glob("skills/*/SKILL.md")
        )

    def references(self):
        return sorted(p.name for p in self.root.glob("references/*.md"))

    def skill(self, name):
        if name not in self.skills():
            raise KeyError(name)
        return (self.root / "skills" / name / "SKILL.md").read_text(
            encoding="utf-8"
        )

    def validate(self):
        manifest = self.manifest
        config = json.loads(
            (self.root / ".mcp.json").read_text(encoding="utf-8")
        )
        if (
            manifest["name"] != "repo-review"
            or manifest["skills"] != "./skills/"
            or manifest["mcpServers"] != "./.mcp.json"
            or config["mcpServers"]["repo-review"]["command"]
            != "swarmauri-review-mcp"
            or len(self.skills()) != 7
            or len(self.references()) != 7
        ):
            raise ValueError("Incomplete plugin")
        for name in self.skills():
            source = self.skill(name)
            if source.splitlines()[1] != "name: " + name:
                raise ValueError(name)
            for target in re.findall(r"\]\(([^)]+)\)", source):
                path = (self.root / "skills" / name / target).resolve()
                if (
                    not path.is_relative_to(self.root.resolve())
                    or not path.is_file()
                ):
                    raise ValueError(target)
        return {
            "version": self.version,
            "skills": self.skills(),
            "references": self.references(),
        }

    def export(self, destination):
        self.validate()
        return shutil.copytree(self.root, Path(destination))

    def marketplace(self, destination):
        self.validate()
        path = Path(destination)
        path.mkdir(parents=True, exist_ok=False)
        self.export(path / "repo-review")
        manifest = path / ".agents/plugins/marketplace.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(
            json.dumps(
                {
                    "name": "repo-review-local",
                    "interface": {"displayName": "Repo Review"},
                    "plugins": [
                        {
                            "name": "repo-review",
                            "source": {
                                "source": "local",
                                "path": "./repo-review",
                            },
                            "policy": {
                                "installation": "AVAILABLE",
                                "authentication": "ON_INSTALL",
                            },
                            "category": "Developer Tools",
                        }
                    ],
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        return path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=["plugin"])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ["info", "validate", "doctor"]:
        sub.add_parser(name)
    for name in ["export", "marketplace"]:
        sub.add_parser(name).add_argument("destination", type=Path)
    args = parser.parse_args()
    plugin = RepoReviewPlugin()
    if args.command in {"export", "marketplace"}:
        print(getattr(plugin, args.command)(args.destination))
        return
    result = plugin.manifest if args.command == "info" else plugin.validate()
    if args.command == "doctor":
        result["launcher"] = shutil.which("swarmauri-review-mcp")
        if not result["launcher"]:
            parser.error("Missing swarmauri-review-mcp on PATH")
    print(json.dumps(result))
