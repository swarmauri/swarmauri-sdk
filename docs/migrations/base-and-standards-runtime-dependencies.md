# Base and standards runtime dependency migration

Build a third-party-free default runtime for `swarmauri_base`, the `swarmauri_standard` kernel, and standalone standards. Keep provider integrations and library-backed implementations in community packages. Preserve distribution names, Python import paths, and plugin entry points where possible.

## Audit baseline

The December 2026 development checkout audit inspected 217 package manifests and their runtime Python imports. It found 83 packages with direct requirements on 51 external distributions, 93 packages with direct requirements or published extras, and 216 packages with an external requirement reachable through default workspace dependencies. These figures describe the audited development checkout. Refresh them against `master` before implementing the migration, since the package layout and membership have changed. The scan excluded build and development requirements, and it did not resolve clean environments across supported platforms.

## Work items

- [ ] Land the Starlette/FastAPI middleware cleanup. Use Swarmauri-owned dispatch protocols, verify incremental ASGI response streaming and cancellation, and keep framework-specific interoperability tests optional.
- [ ] Remove the redundant kernel `toml` declaration and duplicate AWS identity requirements. Preserve compatibility extras. Verify the effective `h11` minimum and `pycparser` ceiling with clean resolution before changing either constraint.
- [ ] Refresh the dependency inventory on `master`. Include published extras, platform markers, runtime imports, and incoming workspace edges. Check undeclared dependencies such as the base identity HTTP client and key loaders, plus Uvicorn, `h2`, and `websockets` transport backends.
- [ ] Move provider and library-backed packages to community. Update the package index, workspace membership, citizenship registry, and facade extras together. Move Doc2Vec embedding and its vector store together.
- [ ] Split protocol policy from backend code for JWT/JWS, X.509, signing, key providers, and transports. Start with the JWT middleware HMAC path so it can run without installing the default asymmetric JWS backends. Validate security behavior against the existing implementations and tests.
- [ ] Extract YAML/TOML codecs, skill front-matter parsing, and NumPy interop from the base default runtime. Preserve existing data-format and vector behavior. Keep Python 3.10 TOML compatibility covered while support remains.
- [ ] Slim the bundled standard kernel. Move provider clients, scientific and image adapters, console integrations, and optional utilities out of the default runtime. Replace the single SciPy Minkowski call with a parity-tested implementation or retire the deprecated component.
- [ ] Propose the Pydantic foundation migration separately. Inventory validation, serialization, schemas, and component inheritance before changing the model boundary.

## Community candidates

| Family | Candidates from the audit |
| --- | --- |
| Provider identity, billing, and models | The 12 vendor `swarmauri_auth_idp_*` packages, Stripe billing, PlayHT TTS, Groq-backed LlamaGuard, AWS EventStream, and the WIMSE agent integration. |
| Hosted storage and messaging | GitHub and GitHub Release storage, GitHub loader, GitHub Release/MinIO/S3FS Git filters, MinIO/S3/S3FS/S3-over-SFTP storage, and RabbitMQ and Redis publishers. |
| Scientific and document tooling | Doc2Vec embedding and vector store, NMF embedding, BeautifulSoup and YAKE parsers, Jinja2 prompts, Matplotlib tooling, and the NLTK accessibility evaluator. |
| Concrete transport and crypto backends | HTTPX and `websockets` transports, and the Paramiko, GnuPG, and PyNaCl/PKCS#11 crypto adapters. Review the Uvicorn runner and shared `h2` engine as backend splits. |

## Completion checks

- Build wheels for the affected base and standards packages and inspect the generated runtime metadata.
- Resolve clean installations across supported Python versions and relevant platform markers. Check the full dependency closure and separately test opt-in integrations.
- Verify existing facade imports, plugin discovery, serialized models, and the public middleware dispatch contract. Run the repository’s package-isolated tests for migrated implementations.
