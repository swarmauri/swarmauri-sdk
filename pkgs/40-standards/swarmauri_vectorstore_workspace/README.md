# swarmauri_vectorstore_workspace

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_vectorstore_workspace</strong></p>
<p align="center">Workspace file revisions and source-aware vector retrieval.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_vectorstore_workspace/"><img alt="pypi: swarmauri_vectorstore_workspace unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_vectorstore_workspace%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/pyproject.toml"><img alt="Source version: 0.1.1" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.1&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_vectorstore_workspace/"><img alt="pypi downloads: swarmauri_vectorstore_workspace: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_vectorstore_workspace%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/README.md"><img alt="README hits: swarmauri_vectorstore_workspace" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_vectorstore_workspace/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Workspace file revisions and source-aware vector retrieval.

### Why This Package

`WorkspaceVectorStore` provides a separately installable implementation for Swarmauri callers.

### When to Use

Use a backend that preserves supplied vectors, keys, metadata, and replacements. Use one writer per workspace and serialize update calls through that store instance. The SDK filesystem vector store can back the workspace index and persist it through its explicit save and load methods.

### Features

- Workspace file revisions and source-aware vector retrieval.
- Use `WorkspaceVectorStore` directly from Python.

### Non-Goals

The public surface is the component and its documented options.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The source example runs in the SDK workspace.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_vectorstore_workspace` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_vectorstore_workspace` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_vectorstore_workspace` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_vectorstore_workspace
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/docs/readme/quick_start.py).

```python
from swarmauri_embedding_workspace.WorkspaceEmbedding import WorkspaceChunk
from swarmauri_vectorstore_workspace import WorkspaceVectorStore


def index_example(store: WorkspaceVectorStore):
    store.replace_file(
        "src/retries.py",
        "rev1",
        [WorkspaceChunk("src/retries.py", 0, 1, "retry", 4, 6)],
    )
    return store.search("retry", path_scope="src")
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swarmauri_vectorstore_workspace` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/docs/readme/usage.py).

```python
from swarmauri_embedding_workspace.WorkspaceEmbedding import WorkspaceChunk
from swarmauri_vectorstore_workspace import WorkspaceVectorStore


def index_example(store: WorkspaceVectorStore):
    store.replace_file(
        "src/retries.py",
        "rev1",
        [WorkspaceChunk("src/retries.py", 0, 1, "retry", 4, 6)],
    )
    return store.search("retry", path_scope="src")
```
<!-- readme-standards:end example.usage -->

**Workspace CLI**

Run from the same workspace root each time. Choose a private database path
outside version control and use a separate database for each workspace.

```sh
workspace-vectorstore --db local.sqlite index README.md CONTRIBUTING.md
workspace-vectorstore --db local.sqlite index-packages pkgs/pyproject.toml
workspace-vectorstore --db local.sqlite search "workspace vector retrieval" --top-k 3
workspace-vectorstore --db local.sqlite search "agent" --path pkgs/50-community --json
workspace-vectorstore --db local.sqlite remove CONTRIBUTING.md
```

The CLI uses SQLite and deterministic hashed token counts for offline ranking.
It needs no API key or model download. Search opens the database read-only.
The default is five hits. Use `--top-k` from 1 to 100 and `--path` for a file
or directory. JSON includes the full matching chunks and source metadata.

`index` replaces each named file in 40-line chunks. `index-packages` reads
explicit member directories in the uv workspace manifest, without importing
the packages or expanding globs. It indexes each project's name, version,
description and keywords as one record. Reindex changed paths and use
`remove` for deleted files or retired members. Removal leaves source files
intact. Each write command commits as a single transaction.

### Configuration

Configure the component at construction. See [the source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/swarmauri_vectorstore_workspace/WorkspaceVectorStore.py) for supported inputs.

### Error Handling

Invalid inputs raise an exception before a result is returned. See the API and package regression tests for concrete cases.

### Best Practices

Use the provided example to exercise the component with your configuration before depending on it.

---

## Package Boundary

### What It Owns

Workspace file revisions and source-aware vector retrieval.

### Public API and Import Surfaces

Import `WorkspaceVectorStore` from `swarmauri_vectorstore_workspace`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `workspace-vectorstore` → `swarmauri_vectorstore_workspace.cli:main`
- `swarmauri.vector_stores` → `WorkspaceVectorStore` → `swarmauri_vectorstore_workspace:WorkspaceVectorStore`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The package manifest declares the Swarmauri collaborators used by this component.

### Protocol Consumers

Applications can construct the component directly using the import shown above.

### Extensions

Use the corresponding SDK interface when adding another implementation.

---

## Operations and Readiness

### Operational Requirements

Configure the component as shown in the example. Match the lifetime of stored records and injected collaborators to the application.

### Health and Observability

Use package tests and inspect exceptions from component calls.

### Security and Resource Limits

Index only trusted, workspace-relative UTF-8 files up to 1 MiB each.
Text indexing accepts at most 40,960 lines per file. Keep secrets out of
the index. The SQLite file contains plaintext content, paths and vectors.
Protect it like the source files. Search scans the selected documents.

### Compatibility

The package supports Python 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_vectorstore_workspace pytest` from the package directory.

### Certification Status

Planning release.

### Evidence

The source examples and package tests document the supported behavior.

---

## FAQ

### Why

Workspace file revisions and source-aware vector retrieval.

### How

Run the source example under Getting Started.

### When

Re-run the package tests after changing the backend, distance model, or embedding configuration used by your application.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_vectorstore_workspace).

### Related Packages

See [swarmauri-core](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/10-interfaces/swarmauri_core) for interfaces and shared types.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_vectorstore_workspace](https://pypi.org/project/swarmauri_vectorstore_workspace/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

See the [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md).

### Development Setup

Use the SDK workspace to run package tests and the README examples.

### Notes for Maintainers

Update both maintained examples when changing the public API.

---

## Governance

### Ownership and Decision Making

The SDK maintainer review process applies.

### Standards and Policies

See the [README policy](https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md).

### Lifecycle and Migration

Planning stage. Install from a checkout while the package is unpublished.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_vectorstore_workspace/NOTICE) for attribution.
<!-- readme-standards:end notices -->
