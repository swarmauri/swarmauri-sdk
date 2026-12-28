# Runtime dependencies in base, the standard kernel and standards

Keep default installations small. Preserve distribution names, imports and
entry points when moving provider integrations to community. This tracker
describes the work. Package moves and runtime changes land separately.

## Current inventory

The [per-package inventory](base-and-standards-runtime-dependencies.csv)
covers the 640 active workspace members in layers 20, 30 and 40 at
[9431695441](https://github.com/swarmauri/swarmauri-sdk/commit/943169544144fb24d84eef400481ad5240a6fa19),
including the concrete records in #6537. The previous development checkout
covered 217 packages. The different scopes preclude a direct growth comparison.

| Layer | Members | Direct external | Direct or optional external | Reachable external | Beyond core/base |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20 base | 1 | 1 | 1 | 1 | 0 |
| 30 kernel | 40 | 5 | 5 | 40 | 2 |
| 40 standards | 599 | 257 | 267 | 597 | 164 |
| Total | 640 | 263 | 273 | 638 | 166 |

Each count refers to packages. The direct requirements span 52 distinct
external distributions. Counts include approved dependencies so that policy
changes do not change the measured baseline.

### How to refresh

1. Read the members listed in `pkgs/pyproject.toml` and normalize project
   names across all 851 workspace distributions at the pinned commit.
2. Evaluate runtime requirement markers for CPython 3.12 on Linux x86-64.
   Record external requirements in published extras separately. Exclude
   build and development groups.
3. Walk each member's default workspace edges, including explicitly requested
   extras, until no new edges remain. Stop at external distributions. Record
   incoming direct workspace dependents for each member. Repeat the walk
   without following edges out of `swarmauri_standard` to isolate kernel costs.
4. Compare against the active core/base external requirements of HTTPX,
   NumPy, Pydantic, PyYAML and TOML. Review actual imports and clean wheel
   installs before moving a package. Manifest analysis cannot establish
   runtime usage, resolve external subdependencies or certify other platforms.

## Placement decisions

Standards may use `jsonschema` for JSON Schema validation, including through
workspace dependencies. This allowance does not require adding it to base.
A required third-party implementation outside the baseline and this exception
places tools, agents and toolkits in community. Caller-supplied providers and
unrequested optional extras do not count.

Of 43 layer-40 tools, agents and toolkits beyond the baseline, 37 reach
additional dependencies only via the standard kernel. Reassess these after
the kernel cleanup. The six remaining cases have independent paths.

| Distribution | Additional requirements outside kernel paths | Decision |
| --- | --- | --- |
| `swarmauri_agent_missingness` | pandas through the evaluator | Move to 50 |
| `swarmauri_agent_wimse` | TBA JWT, WIMSE and JOSE integrations | Move to 50 |
| `swarmauri_tool_matplotlib` | matplotlib and pandas | Move to 50 |
| `swarmauri_agent_package_maintenance` | jsonschema | Keep in 40 |
| `swarmauri_agent_runner` | jsonschema | Keep in 40 |
| `swarmauri_tool_askuser` | jsonschema | Keep in 40 |

## Phased implementation

1. **Move the three confirmed integrations (#6541).** Update the workspace, catalog,
   facade registration and extras, examples and README metadata together.
   Test both WIMSE exports and both plotting tools. Verify installed entry
   points and ensure the default facade does not pull in Matplotlib.
2. **Reduce the standard kernel.** Trace consumers of HTTP, file, image and
   numeric helpers. Remove duplicate requirements after checking effective
   constraints, including h11 and pycparser. Measure the 37 kernel-only
   cases again and document any remaining independent dependencies.
3. **Isolate framework and provider integrations.** Check Starlette and
   FastAPI middleware against SDK dispatch protocols, including incremental
   ASGI response streaming and cancellation. Audit identity, billing,
   messaging and transport providers, optional imports and remaining storage
   adapters. Keep paired Doc2Vec packages together. Check reverse dependents
   before moving each family.
4. **Separate policy from backends.** Start with JWT middleware and its
   optional signing providers. Preserve existing verification behavior and
   run compatibility tests before splitting key, signing, X.509 and transport
   adapters. Review Uvicorn, h2 and websockets requirements explicitly.
5. **Narrow foundation dependencies.** Measure YAML and TOML parsing, skill
   front matter and NumPy interoperability separately. Treat Pydantic as
   its own design decision with an inventory of schema generation, model
   inheritance, serialization and validation behavior.
6. **Enforce placement in CI.** Compare manifests and runtime imports with
   the approved baseline. Test transitive edges, explicit extras, platform
   markers and the jsonschema exception. Report dependency paths for new
   violations and require a documented owner for exceptions.

For every phase, build wheels, inspect metadata and resolve clean default and
opt-in installations on supported Python versions. Run isolated package
tests, verify public imports, plugin discovery and serialized model round
trips, then refresh the inventory against the resulting master commit.
