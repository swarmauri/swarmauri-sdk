# Layer 60 placement audit

Reviewed against master `837eade751` and the original #6533 head `e33daeb68f`.
The baseline contains 15 Python distributions and one documentation-only
directory. The PR originally added a sixteenth distribution here.

Keep `EmbedXMP` in 60 by explicit exception. Classify tools, agents and
toolkits using their required runtime dependencies, including those reached
through workspace packages. Exclude test and optional dependencies unless
required by the consumer. The core/base runtime manifests include Pydantic,
HTTPX, NumPy, PyYAML, TOML and a conditional tomli dependency. Additional
required third-party dependencies place a component in 50.

## Image provenance changes in #6533

| Original package or bundle | Evidence | Result |
| --- | --- | --- |
| `media_signer` | `MediaSigner._signer.MediaVerifier` inherits `ComponentBase`. `MediaSigner` extends it. | Moved to 40, order 2, after its signing providers |
| `swarmauri_tool_signimage` | Exports `SignImageTool(ToolBase)` and imports `MediaSigner` | Moved to 50, order 0. Requires cryptography |
| `swarmauri_tool_verifyimage` | Exports `VerifyImageTool(ToolBase)` and uses the signing tool package | Moved to 50, order 1. Inherits the signing dependency |
| Codex image provenance bundle | Manifest, skills, installer and MCP scripts with no SDK component export | Moved to `pkgs/60-plugins/swarmauri_plugin_image_provenance` with marketplace ID `image-provenance` |

The three Python distribution and import names are unchanged. The Codex
bundle is a marketplace directory without a Python distribution. The repo
review bundle already lives in layer 60. The SDK authoring plugin remains in
`plugins/swarmauri-sdk-authoring` by explicit exception.

## Seven remaining component packages

These are migration recommendations for existing layer 60 packages.
Move their facade registrations with the packages and preserve dependency order.

| Package | Required runtime dependency evidence | Target |
| --- | --- | --- |
| `swarmauri_tool_inspectcontent` | Core, base and Pydantic | 40 |
| `swarmauri_tool_signcontent` | Core, base and Pydantic. The provider is caller-supplied. | 40 |
| `swarmauri_tool_verifycontent` | Core, base and Pydantic. The provider is caller-supplied. | 40 |
| `swarmauri_toolkit_image` | Generation requires Pillow and signing requires cryptography | 50 |
| `swarmauri_agent_image_tool` | Requires ImageToolkit | 50 |
| `swarmauri_agent_image_skill` | Requires ImageToolAgent | 50 |
| `swarmauri_toolkit_review` | Requires `swarmauri_evaluator_missingness`, which requires pandas. MCP alone is optional. Replace the third-class facade entry with second-class membership. | 50 |

The existing `swarmauri_tool_generateimage` in 40 also needs review for a
move to 50 because it requires Pillow. It is outside this layer 60 inventory.

## Other layer 60 directories

| Directory | Finding |
| --- | --- |
| `EmbedXMP` | Keep in 60 as an explicit exception despite its `EmbedXmpBase` inheritance. |
| `embedded_signer` | Exports plain `EmbedSigner`. It consumes component packages. Keep in 60. |
| `example_plugin` | Standalone example with a generic plugin entry point and no component export. Keep in 60. |
| `swarmauri_plugin_repo_review` | Plain `RepoReviewPlugin` wraps the Codex bundle. Keep in 60. |
| `swarmauri_plugin_review_bench` | Plain `ReviewBenchPlugin`. Keep in 60. |
| `zdx` | Documentation utilities without a component export. Keep in 60. |
| `wcag_pdf_pytest` | README only. No package manifest or workspace member. Check whether the documentation is still needed before retiring it. |
