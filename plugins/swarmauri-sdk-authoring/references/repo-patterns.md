# Swarmauri SDK Repo Patterns

Use these rules before changing SDK package surfaces.

## Package Families

- Core interfaces live in `pkgs/10-interfaces/swarmauri_core/swarmauri_core`.
- Base classes and mixins live in `pkgs/20-bases/swarmauri_base/swarmauri_base`.
- Built-in concretes live in `pkgs/30-standard-kernel/swarmauri_standard/swarmauri_standard`.
- First-class standalone packages live in `pkgs/40-standards`.
- Second-class community packages live in `pkgs/50-community`.
- Experimental packages live in `pkgs/70-experimental`.
- Python plugin packages live in `pkgs/60-plugins`.
- Aggregate packages live in `pkgs/80-facades`.
- Runnable demo projects live in `pkgs/90-demos`, above plugins and facades. Index each demo and keep its own lockfile for standalone runs.
- Codex plugins live in top-level `plugins`.

## Metadata

- Require Python `>=3.11,<3.16` and classifiers for Python 3.11 through 3.15.
- Verify each active package's own readme-standards dev dependency and configuration using [package-readme.md](package-readme.md).
- Use Apache-2.0 licensing.
- For new Swarmauri packages, list only Jacob Stewart `<jacob@swarmauri.com>` as the author.
- Use `Development Status :: 1 - Planning` for new packages unless an existing adjacent package proves a different rule.
- Include a descriptive summary and package-specific keywords.

## Workspace Membership

- Add standalone package members to `pkgs/pyproject.toml` when they should be installed and tested with the workspace.
- Keep entries sorted consistently with the surrounding family block.
- Do not alter unrelated existing workspace entries.

## Validation

Run these from the repository root for every changed package member:

```bash
uv run --directory <member> --package <name> ruff format .
uv run --directory <member> --package <name> ruff check . --fix
uv run --package <name> --directory <member> pytest
```

If `pkgs/80-facades/swarmauri/swarmauri/interface_registry.py` or `plugin_citizenship_registry.py` changes, also run the focused `pkgs/80-facades/swarmauri` registry tests.
