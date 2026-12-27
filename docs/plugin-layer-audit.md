# Layer 60 placement audit

Reviewed against master `837eade751` and the original #6533 head `e33daeb68f`.
The baseline contains 15 Python distributions and one documentation-only
directory. The PR originally added a sixteenth distribution here.

The test for component citizenship is the public package export, including
indirect inheritance. A console command, plugin entry point or consumer of a
tool does not, by itself, establish component citizenship. This audit checks
package roots, exported classes, base definitions and workspace registrations.

## Image provenance changes in #6533

| Original package or bundle | Evidence | Result |
| --- | --- | --- |
| `media_signer` | `MediaSigner._signer.MediaVerifier` inherits `ComponentBase`. `MediaSigner` extends it. | Moved to 40, order 2, after its signing providers |
| `swarmauri_tool_signimage` | Exports `SignImageTool(ToolBase)` and imports `MediaSigner` | Moved to 40, order 3 |
| `swarmauri_tool_verifyimage` | Exports `VerifyImageTool(ToolBase)` and uses the signing tool package | Moved to 40, order 4 |
| Codex image provenance bundle | Manifest, skills, installer and MCP scripts with no SDK component export | Moved to `pkgs/60-plugins/swarmauri_plugin_image_provenance` with marketplace ID `image-provenance` |

The three Python distribution and import names are unchanged. The Codex
bundle is a marketplace directory without a Python distribution. The repo
review bundle already lives in layer 60. The SDK authoring plugin remains in
`plugins/swarmauri-sdk-authoring` by explicit exception.

## Eight remaining component packages

These are migration recommendations. Keep the first-class and second-class
choice aligned with the owner of each component. Verify dependencies and
update facade registrations in each migration.

| Package | Export and base | Recommended action |
| --- | --- | --- |
| `EmbedXMP` | `EmbedXMP(EmbedXmpBase)` inherits `ComponentBase` | Move to 40 and check the EmbeddedSigner consumer |
| `swarmauri_tool_inspectcontent` | `InspectContentTool(ToolBase)` | Move to 40 with the content tools |
| `swarmauri_tool_signcontent` | `SignContentTool(ToolBase)` | Move to 40 after its provenance provider |
| `swarmauri_tool_verifycontent` | `VerifyContentTool(ToolBase)` | Move to 40 after its provenance provider |
| `swarmauri_toolkit_image` | `ImageToolkit(ToolkitBase)` | Move to 40 after the generation and signing tools |
| `swarmauri_agent_image_tool` | `ImageToolAgent(AgentBase)` | Move to 40 after ImageToolkit |
| `swarmauri_agent_image_skill` | `ImageSkillAgent(ImageToolAgent)` | Move to 40 after ImageToolAgent |
| `swarmauri_toolkit_review` | `ReviewToolkit(ToolkitBase)` | Move to 40 or 50 after checking its tool dependencies. Replace its third-class registry row. Keep the consuming Codex integration in 60. |

## Other layer 60 directories

| Directory | Finding |
| --- | --- |
| `embedded_signer` | Exports plain `EmbedSigner`. It consumes component packages. Keep in 60. |
| `example_plugin` | Standalone example with a generic plugin entry point and no component export. Keep in 60. |
| `swarmauri_plugin_repo_review` | Plain `RepoReviewPlugin` wraps the Codex bundle. Keep in 60. |
| `swarmauri_plugin_review_bench` | Plain `ReviewBenchPlugin`. Keep in 60. |
| `zdx` | Documentation utilities without a component export. Keep in 60. |
| `wcag_pdf_pytest` | README only. No package manifest or workspace member. Check whether the documentation is still needed before retiring it. |
