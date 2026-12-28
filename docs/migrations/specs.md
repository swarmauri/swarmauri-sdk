# Wire shapes and core interfaces

The `swarmauri_specs` distribution owns dictionary layouts used in interface signatures. It has no runtime dependencies. `swarmauri_core` imports these definitions and preserves the historical imports. New consumers that import specs directly should declare it in their own dependencies.

Typed dictionaries describe keys to type checkers. Validate external data before using it. Use `swarmauri_values` for records with runtime validation, identity or serialization rules.

## Architectural decision

The catalog assigns `swarmauri-specs` the atomic-foundation role. Its family field groups definitions for packaging. No caller selects a wire layout at runtime. Two variants of a dictionary would make keys or optionality ambiguous across providers. The required invariants are one class identity per layout, standard-library imports only, and unchanged keys and requiredness.

| Candidate and inspected symbols under pkgs | Reusable behavior | Gap and decision |
| --- | --- | --- |
| 00-typing/swarmauri_typing, UnionFactory and IntersectionFactory | Compose annotated types for registry-backed models | Certificate fields and ASGI keys have no union factory behavior. Keep generic machinery independent of domain schemas. |
| 10-interfaces/swarmauri_core, ICertService, ICipherSuite, IMiddleware and IQueuedLipSync | Define provider operations and their signatures | Embedding dictionaries here makes schema-only consumers install and import the operation contracts. Keep methods here and refer to canonical specs. |
| 15-values/swarmauri_values, CryptoKeyRef and VerificationResult | Validated records and projections | Values already imports core and Pydantic. A reverse dependency would cycle, and runtime models would change ordinary dictionary semantics. |
| 20-bases/swarmauri_base, CipherSuiteBase and middlewares.http.Request | Share normalization and request handling | Registry state and live handles cannot be dependencies of core. Keep these as consumers. |
| 40-standards/swarmauri_transport_httpx, HttpxResponse and provider distributions in 50-community and 70-experimental | Implement concrete operations | Different transports still exchange the same keys. Adding a provider variant or composing implementations cannot give independent consumers a common lower-layer definition. |

The package catalog, workspace sources, package entry points and 80-facades/swarmauri plugin citizenship registry have no existing selectable schema provider. The retired kernel provides no fallback. Specs exposes no entry points, resource types, base classes or facade discovery hooks. Import its modules directly. Its development tools, examples and tests add no runtime requirements.

Core depends only on specs. Values and bases consume core. The workspace, standalone demo locks and clean-install validator must resolve the same specs checkout as core. Existing certificate, middleware, cipher and video providers can continue to use the aliases below. Tests cover all thirteen import identities, required keys and isolated imports. Publish specs before a future release of core that requires it.

## Import migration

| Existing import | Canonical import |
| --- | --- |
| `swarmauri_core.certs.ICertService.SubjectSpec` | `swarmauri_specs.certs.SubjectSpec` |
| `swarmauri_core.certs.ICertService.AltNameSpec` | `swarmauri_specs.certs.AltNameSpec` |
| `swarmauri_core.certs.ICertService.BasicConstraintsSpec` | `swarmauri_specs.certs.BasicConstraintsSpec` |
| `swarmauri_core.certs.ICertService.KeyUsageSpec` | `swarmauri_specs.certs.KeyUsageSpec` |
| `swarmauri_core.certs.ICertService.ExtendedKeyUsageSpec` | `swarmauri_specs.certs.ExtendedKeyUsageSpec` |
| `swarmauri_core.certs.ICertService.NameConstraintsSpec` | `swarmauri_specs.certs.NameConstraintsSpec` |
| `swarmauri_core.certs.ICertService.CertExtensionSpec` | `swarmauri_specs.certs.CertExtensionSpec` |
| `swarmauri_core.cipher_suites.types.KeyRef` | `swarmauri_specs.cipher_suites.KeyRef` |
| `swarmauri_core.cipher_suites.types.OpSupports` | `swarmauri_specs.cipher_suites.OpSupports` |
| `swarmauri_core.cipher_suites.types.Features` | `swarmauri_specs.cipher_suites.Features` |
| `swarmauri_core.cipher_suites.types.NormalizedDescriptor` | `swarmauri_specs.cipher_suites.NormalizedDescriptor` |
| `swarmauri_core.middlewares.IMiddleware.Message` | `swarmauri_specs.middlewares.ASGIMessage` |
| `swarmauri_core.video_lipsync.types.LipSyncJobEvent` | `swarmauri_specs.video_lipsync.LipSyncJobEvent` |
