# C2PA signing and trust audit

Reviewed against SDK commit `5c245f84d1` and the published 0.1.0 C2PA provider. The changes are confined to the C2PA distribution and documentation. The public SDK continues to accept independently configured signing and verification policies.

## Reuse decisions

| Existing surface | Decision and reason |
|---|---|
| `swarmauri_core.provenance` and `ProvenanceBase` | Keep Artifact, SignedArtifact, create, sign, embed, derive, history and verify. Keep the local PEM path and its signing checks. A C2PA-specific VerificationPolicy subclass carries timestamp roots and expiry without changing the other providers. |
| `swarmauri_core.crypto.types.KeyRef` and `IKeyProvider` | Keep key discovery and version selection in the application. Use a material-free EC reference with SIGN usage. Key providers manage keys and handles. They do not define detached signing. |
| `ISigning`, `Signature`, `SigningBase` | Invoke sign_bytes with ES256 on the application event loop. Check the single DER signature with the leaf certificate before returning it to the native callback. A service can resolve the handle internally. |
| `swarmauri_signing_ecdsa`, `swarmauri_signing_cryptwalk` | EcdsaEnvelopeSigner expects a local PEM or cryptography key object. CryptwalkSigning advertises Ed25519. Neither supplies the needed remote P-256 operation. Keep backend-specific HTTP calls in a [reference adapter](../../pkgs/40-standards/swarmauri_provenance_c2pa/docs/examples/vault_transit.py). |
| `ICertService`, `swarmauri_certs_remote_ca`, `swarmauri_certs_x509verify` | Retain CSR, issuance, parsing and generic certificate verification at the provisioning boundary. Signing a certificate and signing a C2PA claim are separate operations. The native C2PA reader checks the claim, asset binding, timestamp and signing chain. |
| `IHttpClient`, `swarmauri_transport_httpx` | Stream the two official PEMs over HTTPS with redirects disabled, a size limit, timeout, reviewed hashes and an atomic local file replacement per digest. Use a dedicated client with no signing credentials. |
| `SignContentTool`, `InspectContentTool`, `VerifyContentTool` | Keep the existing injection points. Inspection alone does not authenticate claims. The separate Ed25519 image sidecar workflow is unchanged. |
| `c2pa-python` 0.39.2 | Reuse Signer.from_callback, the native RFC 3161 URL option and separate manifest and TSA trust kinds. No new certificate authority, timestamp protocol or global trust registry. |

## Deployment boundaries

The signer receives the native signing input and may be called multiple times. Only trusted application code should select the key, certificate, backend and permitted claims. Keep policy enforcement, access controls, request auditing and rotation at the signing service. A timeout cancels the client wait but cannot revoke a request already accepted remotely. Protect client connections and keep credentials out of serialized component state.

Only fetch official lists with an unauthenticated public HTTP client. A changed digest, missing offline file or expired pin set blocks policy construction. An already issued expired policy returns indeterminate. Call verification_policy regularly to check for changes. Offline operation cannot observe a withdrawal before refresh. Online OCSP and remote manifest fetching remain disabled. No claim of C2PA program conformance, production key custody or public certificate issuance follows from these tests.

## Reference points

- [Official C2PA trust lists](https://github.com/c2pa-org/conformance-public/tree/main/trust-list)
- [Native trust kinds and settings](https://github.com/contentauth/c2pa-rs/blob/c2pa-v0.92.9/sdk/src/settings/mod.rs)
- [Vault Transit signing request](https://developer.hashicorp.com/vault/api-docs/secret/transit#sign-data)
- [Configuration and usage](../../pkgs/40-standards/swarmauri_provenance_c2pa/README.md#configuration)
