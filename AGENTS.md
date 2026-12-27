# Contribution Guide

Follow these high-level steps when updating this repository:

- **Style and Linting** – run `uv run --directory <member> --package <name> ruff format .` followed by `ruff check . --fix` inside each changed package under `pkgs/`.
- **Tests** – execute tests in isolation from `pkgs/` with `uv run --package <name> --directory <member> pytest`.
- **Documentation and Style** – keep code consistent with [STYLE_GUIDE.md](STYLE_GUIDE.md).
- **Pull Requests** – ensure commits are well described and reference related issues if applicable.
- **Default Branch** – the repository's default branch is `master`.

Plugins should be instantiated directly;
avoid using the ``PluginManager`` unless explicitly directed otherwise.

## Test placement

Write new tests as pytest modules. Either of these approaches is valid.

- Add a test to the owning package’s `tests/` directory.
- Create or extend a standalone pytest plugin and place the test in its `src/` tree.

A plugin is useful when several packages share the same checks.

## Swarmauri Package Requirements

- Every active Python package must declare `"readme-standards==0.1.6; python_version >= '3.11'"`
  in its own `[dependency-groups].dev` list and configure
  `[tool.readme_standards]` with `policy = "package-guide-v1"`. The workspace
  dependency alone is insufficient. Follow the [README policy](tools/readme/POLICY.md)
  and [contributor steps](CONTRIBUTING.md#package-readme-requirements) to maintain
  examples, render generated regions and pass the package check before submitting.
- All Swarmauri packages must include the Swarmauri SVG branding in their
  `README.md`, the completed badge set (downloads, hits, supported Python
  versions, license, and release version), a dedicated **Features** section,
  installation instructions for both `uv` and `pip`, and usage guidance that
  explains the expected workflows.
- `pyproject.toml` entries for new Swarmauri packages must specify the planning
  development-stage classifier, a descriptive summary, detailed keywords, and
  list Jacob Stewart `<jacob@swarmauri.com>` as an author (do not add the
  Swarmauri organization as a separate author entry).
- Set `requires-python = ">=3.11,<3.16"` and include a classifier for each
  Python version from 3.11 through 3.15. Document the same supported range.
- Branding asset locations:
  - Swarmauri theme SVG:
    `https://github.com/swarmauri/swarmauri-sdk/blob/3d4d1cfa949399d7019ae9d8f296afba773dfb7f/assets/swarmauri.brand.theme.svg`
