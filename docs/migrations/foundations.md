# SDK foundations and public paths

The phase 6 baseline is the phase 5 worktree at `5c49dd5e77`. The [contract inventory](foundation-contracts.csv) records 329 retained declarations and 56 under review, including paths and locally declared public method names. The architecture suite flags disappearance, renaming or removal of these methods. A migration must update the relevant row with the consumer tests and compatibility decision. The inventory does not check every signature, inherited method or serialized field.

## Ownership

- Keep the [generic typing machinery](../typing-layer-audit.md) in 00 without runtime dependencies. Preserve both intersection operations. Core may use typing. A future values package can use core and typing. Base may use those lower layers. No values package is introduced in this change.
- Keep service ownership fields on ServiceMixin. Its private identity parent generates IDs. The private shared metadata root uses the existing YAML, TOML, service and dynamic registration infrastructure. It does not create a registry namespace. ComponentBase and ObserveBase remain separately registered. Only ComponentBase mixes in LoggerMixin. FormatterBase, HandlerBase and LoggerBase remain on the logging-free branch so building a logger cannot request another logger.
- Preserve the public model fields and discriminator values. Model equality and decoded payloads are the compatibility boundary. Do not rely on JSON object key order. Compare signed payload bytes separately where a consumer signs serialized output.
- Preserve the existing C2PA and OpenBao dependency paths without swarmauri_standard. No provider, variant or publication workflow changes are included.

## Evidence holds

Do not delete a class based only on an absent runtime import. Check facade references, aliases, application state, documentation, direct users and downstream API commitments. For example, ChainBase remains named in the interface registry and ImportMemoryModuleTool remains named in the citizenship registry. Keep current paths until a replacement, migration window and rollback fixture are identified. The inventory records holds individually.

## Verification and rollback

Run `python -m pytest -q scripts/tests/test_sdk_architecture.py` from the repository test environment. Run package tests for swarmauri_typing and swarmauri_base in isolation. The metadata tests cover historical JSON payloads, YAML and TOML reconstruction, default logger assignment and handler formatting. The subclass tests exercise unions, intersections and registry constraints.

Build local wheels for typing, core and base together. Install only these wheels and their runtime dependencies in an empty environment and run `python -I scripts/verify_base_runtime.py`. The runtime verifier rejects swarmauri_standard, checks core declarations and verifies component registration and method resolution. Run representative downstream logging packages independently.

For rollback reproduce the three wheels from the phase 5 revision and the saved dependency lock in a separate environment. Restore them as one set and repeat the runtime and consumer checks. No published version or global environment needs to change.
