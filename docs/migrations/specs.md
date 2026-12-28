# Wire shapes and core interfaces

The `swarmauri_specs` distribution owns dictionary layouts used in interface signatures. It has no runtime dependencies. `swarmauri_core` imports these definitions and preserves the historical imports. New consumers that import specs directly should declare it in their own dependencies.

Typed dictionaries describe keys to type checkers. Validate external data before using it. Use `swarmauri_values` for records with runtime validation, identity or serialization rules.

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
