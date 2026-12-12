# Package README rules

Every active SDK Python package must meet the repository's `tools/readme/POLICY.md`
and the package README requirements in `CONTRIBUTING.md`, including packages
outside the uv workspace.

## Manifest

- Add `"readme-standards==0.1.6; python_version >= '3.11'"` to the package's own
  `dev` list under `[dependency-groups]`. Match the workspace pin. Keep this
  development tool separate from runtime dependencies.
- Require `[tool.readme_standards]` with `policy = "package-guide-v1"`. Start
  from a compliant package such as `pkgs/40-standards/swarmauri_storage_s3`.
  Verify the repository, ref, package path, layer, lifecycle, license, notice,
  distribution name and publication status. Use `published = false` for
  unpublished distributions.
- Resolve the shared `tools/readme/brands.toml` relative to the package.
  Use Swarmauri branding by default and the Tigrbl theme for Tigrbl packages.
- Declare quick start and usage sources under `docs/readme/`, real test paths
  and package-specific status links. Use explicit pytest marker decorators.
  Keep certification and evidence claims limited to checks actually performed.

## Author and verify

Use the manifest name as H1. Preserve the package-guide-v1 heading tree,
separators and managed regions. Write concrete features, prerequisites, expected
results and workflows. Generate branding, badges, uv, pip and Poetry installation
instructions and examples from the configured inputs. Remove copied references
to the template package.

From the repository root, substitute the package directory for `PACKAGE`.

```bash
uv run --no-project --python 3.12 --with readme-standards==0.1.6 readme-standards render --root PACKAGE --write
uv run --no-project --python 3.12 --with readme-standards==0.1.6 readme-standards check --root PACKAGE
```

Review the diff, run the referenced example tests and require a passing check.
Fix missing headings or prose directly. Correct generated content at its source
and render again.
