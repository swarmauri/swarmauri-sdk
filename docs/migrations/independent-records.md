# Migrating independent SDK records

Use `swarmauri_core.<family>` for interfaces and `swarmauri_base.<family>` for registered bases. For shared model, live, tool, experiment and proof-of-possession values, use the [base modules](record-ownership.md). Declare `swarmauri_base` when constructing these values. Code that only accepts a value can use its `I` contract, such as `IGeoPoint`.

## Import map

| Core family | Constructor module | Records |
|---|---|---|
| `conversations` | `swarmauri_base.conversations` | `CompactionPlan` |
| `geo_stores` | `swarmauri_base.geo_stores` | `GeoPoint`, `GeoBounds`, `GeoRecord`, `GeoHit` |
| `image_gens` | `swarmauri_base.image_gens` | `ImageArtifact` |
| `image_stores` | `swarmauri_base.image_stores` | `StoredImage` |
| `processes` | `swarmauri_base.processes` | `ProcessRequest`, `ProcessHandle`, `ProcessEvent`, `ProcessOutput` |
| `tool_llms` | `swarmauri_base.tool_llms` | `ProposedToolCall`, `ToolStep`, `ToolStepResult` |
| `tools` | `swarmauri_base.tools` | `ToolDefinition` |
| `mre_crypto` | `swarmauri_base.mre_crypto` | `RecipientInfo`, `MultiRecipientEnvelope` |
| `pop` | `swarmauri_base.pop` | `HttpParts`, `CnfBinding`, `PoPVerifyPolicy` |

The old concrete imports are removed. `VerifyPolicy` is now `PoPVerifyPolicy`. A verifier that receives no policy creates its default during verification. The multi-recipient contracts are `IMultiRecipientEnvelope` and `IRecipientInfo`. Use the envelope package for construction.

## Transferring records

```python
from swarmauri_base.tool_llms import ProposedToolCall, ToolStep

call = ProposedToolCall("id", "lookup", {"query": "blue"})
step = ToolStep([], [call])
payload = step.to_payload()
assert ToolStep(**payload) == step
assert call.revised(name="search").name == "search"
```

Use `to_payload()` for domain data and `revised()` to copy a record with validation. Payloads preserve native byte strings, tuples and message objects where applicable. Use the existing transport codec for non-JSON data. Component fields such as `id`, `version` and `name` appear in the payload only when the domain declares them.

Construction accepts positional domain fields in their original order. Pass declared types, including immutable image bytes. As before, freezing a record does not recursively freeze a list or a dictionary.
