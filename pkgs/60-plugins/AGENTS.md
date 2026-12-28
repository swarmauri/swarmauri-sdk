# Plugin placement

Keep standalone plugins in `pkgs/60-plugins/` when they have no
`ComponentBase`-compatible top-level export. They have neither first-class
nor second-class SDK citizenship. **Keep EmbedXMP in layer 60** even though
its exported class inherits from `EmbedXmpBase`.

## Classify tools, agents and toolkits

Inspect package-root exports, including re-exports and inherited base classes.
A tool, agent or toolkit belongs in layer 40 or 50 even if a plugin calls it.

1. Trace required runtime dependencies from `[project].dependencies` through
   workspace packages, including any extras the dependency explicitly requires.
2. Compare required third-party packages with the runtime dependencies of
   `swarmauri_core` and `swarmauri_base`. Exclude development dependencies,
   test fixtures, optional integrations and providers supplied only by callers.
   Allow `jsonschema` for JSON Schema validation in standards, including when
   required through another workspace member.
3. Use `pkgs/50-community/` (second class) if any required third-party plugin
   or library falls outside that baseline. Otherwise use `pkgs/40-standards/`
   for first-class SDK components.

For example, Pydantic is already required by base. An injected provider in
a test does not make it a runtime dependency. A tool requiring cryptography
belongs in 50, as does a toolkit that requires that tool.

## Codex plugins

Keep the manifest, skills and integration code under `pkgs/60-plugins/`.
The sole exception is `plugins/swarmauri-sdk-authoring/`. The image provenance
plugin depends on the signing and verification tools in layer 50.

When moving a package, update its `index.toml` entry, workspace membership,
package paths and applicable facade registry entries. Check the marketplace
source in `.agents/plugins/marketplace.json` for Codex plugins. Existing
misplacements do not set a precedent.
