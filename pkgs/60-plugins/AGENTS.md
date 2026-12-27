# Plugin placement

Use `pkgs/60-plugins/` for standalone packages that have no
`ComponentBase`-compatible top-level export. These packages have neither
first-class nor second-class SDK citizenship.

## Classify the public export

Check what a caller can import from the package root. Inspect re-exports in
`__init__.py` and follow the exported classes' base types. A tool that inherits
from `ToolBase` qualifies through its base class, even when a plugin uses it.

| Package | Location |
| --- | --- |
| First-class SDK component, including a standard tool | `pkgs/40-standards/` |
| Second-class SDK component, including a community tool | `pkgs/50-community/` |
| Standalone plugin without a compatible component export | `pkgs/60-plugins/` |
| Codex plugin | `pkgs/60-plugins/` |
| SDK authoring plugin (the sole Codex exception) | `plugins/swarmauri-sdk-authoring/` |

## Keep tools separate from Codex plugins

For example, a Codex plugin for image provenance can call a signing tool.
Keep the plugin manifest, skills and integration code in the layer 60 package.
Put the package exporting the signing tool in layer 40 or 50 according to its
citizenship. Depend on that package from the plugin. Use the same rule for
agents, toolkits and other SDK components.

When moving a package, update its `index.toml` entry, workspace membership,
package paths and applicable facade registry entries. For a Codex plugin,
also check the source path in `.agents/plugins/marketplace.json`. Follow
this placement rule even if an older package is still in the wrong layer.
