# swarmauri-demo-delegated-https-agents

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri-demo-delegated-https-agents</strong></p>
<p align="center">Run two tool agents and a document service with attenuating delegation over mutual TLS.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-delegated-https-agents/"><img alt="pypi: swarmauri-demo-delegated-https-agents unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri-demo-delegated-https-agents%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/pyproject.toml"><img alt="Layer: demos" src="https://img.shields.io/static/v1?label=Layer&amp;message=demos&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-delegated-https-agents/"><img alt="pypi downloads: swarmauri-demo-delegated-https-agents: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri-demo-delegated-https-agents%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/README.md"><img alt="README hits: swarmauri-demo-delegated-https-agents" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/90-demos/swarmauri_demo_delegated_https_agents/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Two local ToolAgents request one document through a chain of grants. Run this project from the SDK checkout with PowerShell and uv. Replace both paths with existing files.

```powershell
cd pkgs/90-demos/swarmauri_demo_delegated_https_agents
$env:QWEN_GGUF = 'D:\Models\Qwen3-1.7B-Q8_0.gguf'
$env:LLAMA_SERVER = 'D:\llama\llama-server.exe'
uv run --python 3.12 --locked --no-editable delegated-https-agents
```

### Why This Package

Compare what the model asks for with what the document service actually allows.

### When to Use

Use the live run to check certificate identity, scope reduction and revocation across processes.

### Features

```text
                  broker (supervisor, grant store)
                    ^ issues and verifies via mTLS
                    |
editor (2)  --review--> reviewer (1) --fetch--> documents (0)
123 + 456      mTLS     123             mTLS    123 only
    |                     |
    +------ HTTPS --------+----> llama-server (one key per agent)
```

Numbers in parentheses count remaining delegations. The broker narrows the first child to doc:123. At zero the service can read it but cannot delegate again.

**Technical atlas**

[Open all seven panels (PDF)](docs/infographics/delegation.pdf) or open
[the standalone HTML](docs/infographics/index.html) locally. Process IDs
and ports describe one run and change each time.

[![Architecture, depth and verification overview](docs/infographics/overview.png)](docs/infographics/delegation.pdf)

1. [Process architecture](docs/infographics/01-architecture.svg)
2. [Delegation depth](docs/infographics/02-depth.svg)
3. [Request sequence](docs/infographics/03-sequence.svg)
4. [Invoker and broker](docs/infographics/04-invoker.svg)
5. [Grant invariants](docs/infographics/05-invariants.svg)
6. [Revocation and replay](docs/infographics/06-revocation.svg)
7. [Workload identity](docs/infographics/07-identity.svg)

### Non-Goals

All five processes share an OS account. The demo does not isolate hostile local processes.

---

## Getting Started

### Prerequisites

Python 3.11–3.15, uv, a TLS-enabled llama-server executable and a Qwen3-1.7B Q8_0 GGUF. The tested interpreter is Python 3.12. The example never downloads weights.

### Installation

Use the locked command above for local SDK sources. For pip, install the matching SDK distributions from a wheelhouse with `python -m pip install --find-links PATH_TO_WHEELS .`. This example has no published release.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri-demo-delegated-https-agents` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri-demo-delegated-https-agents` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri-demo-delegated-https-agents` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri-demo-delegated-https-agents
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the editor's starting scope without loading a model.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/docs/readme/quick_start.py).

```python
from swarmauri_delegated_https_agents_demo.demo import BOTH

print([permission.target for permission in BOTH])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints both document targets. The live command ends in PASS after exactly one document read and the denial checks.

---

## Usage

### Common Workflows

Inspect the two permitted edge names before running the model.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/docs/readme/usage.py).

```python
from swarmauri_delegated_https_agents_demo.demo import EDGES

print(list(EDGES))
```
<!-- readme-standards:end example.usage -->

### Configuration

Set `QWEN_GGUF` and `LLAMA_SERVER` to absolute paths. The server binds to loopback.

### Error Handling

If model startup fails, check the executable's TLS support and available memory. A different model or chat template may fail the tool-call assertions.

### Best Practices

Use synthetic documents and leave Python assertions enabled.

---

## Package Boundary

### What It Owns

The [supervisor and workers](src/swarmauri_delegated_https_agents_demo/demo.py) create temporary identities, coordinate the run and stop the processes.

### Public API and Import Surfaces

Use `delegated-https-agents` or `python -m swarmauri_delegated_https_agents_demo` in the installed environment.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `delegated-https-agents` → `swarmauri_delegated_https_agents_demo.demo:cli`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Each agent gets a LlamaCppModel and a ChatCompletionsSchemaConverter. The host selects grants outside the prompt.

### Protocol Consumers

HttpxClient calls ASGITransport over mutual TLS. The native inference server uses server TLS and per-agent API keys.

### Extensions

Change prompts and denial cases together to keep the expected tool arguments explicit.

---

## Operations and Readiness

### Operational Requirements

Allow loopback listeners and temporary storage for the CA, certificates and SQLite state.

### Health and Observability

Look for distinct worker PIDs, certificate fingerprints and the depth sequence 2, 1, 0.

### Security and Resource Limits

The local CA and demo user are ephemeral. Production workloads need separate secret storage and provisioning.

### Compatibility

The lockfile resolves SDK packages relative to the checkout. The built wheel declares ordinary package dependencies.

---

## Verification

### Tests

Run `uv run --locked --no-editable pytest -q` for offline CLI and snippet checks after installation. Run the command at the top for real inference.

### Certification Status

This example has no independent certification.

### Evidence

The live run checks rejection of missing certificates, wrong identities, absent grants, access to doc:456 and replay after root revocation.

---

## FAQ

### Why

Why two agents? The reviewer receives less authority than the editor.

### How

How is revocation enforced? The endpoint checks the live ancestry of the presented grant through the broker.

### When

When is the model started? The supervisor starts it once per run and shares it between the agents.

---

## Documentation and Related Packages

### More Documentation

See the [invocation guide](../../../docs/examples/invocations.md#delegated-https-agents).

### Related Packages

See [llama.cpp](../../../pkgs/50-community/swarmauri_llm_llamacpp) and [delegated invoker](../../../pkgs/40-standards/swarmauri_invoker_delegated).

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri-demo-delegated-https-agents](https://pypi.org/project/swarmauri-demo-delegated-https-agents/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Keep the full run reproducible with local assets.

### Development Setup

Run `uv sync --locked --no-editable` from this directory.

### Notes for Maintainers

Keep weights, binaries and generated keys outside the repository.

---

## Governance

### Ownership and Decision Making

SDK maintainers review changes to this example.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

This project replaces the single-file delegated HTTPS example.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_delegated_https_agents/NOTICE) for attribution.
<!-- readme-standards:end notices -->
