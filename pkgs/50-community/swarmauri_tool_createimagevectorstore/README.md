# swarmauri_tool_createimagevectorstore

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_createimagevectorstore</strong></p>
<p align="center">Build an in-memory image collection for cosine similarity search.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_createimagevectorstore/"><img alt="pypi: swarmauri_tool_createimagevectorstore unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_createimagevectorstore%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_createimagevectorstore/"><img alt="pypi downloads: swarmauri_tool_createimagevectorstore: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_createimagevectorstore%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md"><img alt="README hits: swarmauri_tool_createimagevectorstore" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Build an in-memory image collection for cosine similarity search.

### Why This Package

Build and query a small image collection locally with the same interface used by the SDK image query tool.

### When to Use

Use this plugin for an in-memory similarity search over image features that fit comfortably in one process.

### Features

- Supply precomputed embeddings or pass images to your own embedder.
- Keep a URI and JSON metadata with each image ID.
- Replace the collection only after every record passes validation.

### Non-Goals

Use this exact, in-process index for small collections. Persistence, approximate nearest neighbors, image decoding and downloading models belong to callers or external stores.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. This package is unpublished. Start in `pkgs/50-community/swarmauri_tool_createimagevectorstore` in a checkout of the SDK.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_createimagevectorstore` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_createimagevectorstore` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_createimagevectorstore` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_createimagevectorstore
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/docs/readme/quick_start.py).

```python
from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool

creator = CreateImageVectorStoreTool()
summary = creator([{"id": "beach", "embedding": [1.0, 0.0]}])
print(summary["count"], summary["dimensions"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `1 2`.

---

## Usage

### Common Workflows

Pass a nonempty list of records with unique string IDs. Each record has either
`embedding` or `image`. For images, configure `image_embedder` with an
`infer_vector(image)` method. Use the same embedding model for all inputs and queries.
The return value describes the count and dimensions. Pass `creator.vector_store`
to `QueryImageVectorStoreTool` or use `retrieve_by_vector` directly. Higher cosine
scores rank first. Equal scores preserve input order.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/docs/readme/usage.py).

```python
from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool

creator = CreateImageVectorStoreTool()
creator.call(
    [
        {"id": "sea", "embedding": [3, 0], "metadata": {"scene": "coast"}},
        {"id": "peak", "embedding": [0, 4], "uri": "photos/peak.png"},
    ]
)
store = creator.vector_store
if store is not None:
    hit = store.retrieve_by_vector([0.1, 1.0], top_k=1)[0]
    print(hit["id"], hit["uri"])
```
<!-- readme-standards:end example.usage -->

### Configuration

The tool needs no credentials. Inject an embedder at construction for image inputs. Serialized tool settings omit both the runtime embedder and the collection.

### Error Handling

Invalid IDs, dimensions, vectors and metadata raise `ValueError`. Embedder exceptions propagate. A failed call leaves the previous store intact.

### Best Practices

Retain the original image identifiers elsewhere. A successful call replaces the whole collection. Query tools holding an earlier snapshot keep that snapshot.

---

## Package Boundary

### What It Owns

The plugin validates image records, normalizes embeddings and ranks candidates. Metadata is copied on input and output.

### Public API and Import Surfaces

Import `CreateImageVectorStoreTool` from `swarmauri_tool_createimagevectorstore`. Pass `records` to the instance or its `call` method.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `CreateImageVectorStoreTool` → `swarmauri_tool_createimagevectorstore:CreateImageVectorStoreTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply an optional image embedder. It may return a numeric sequence, an object with a vector in `value` or a single such object wrapped in a list.

### Protocol Consumers

The SDK query tool reads `id`, `metadata`, optional `uri` and `score`, and adds its own rank. When a metadata filter is present, the query tool retrieves up to five times
the requested number of candidates (at most 500), then filters those candidates.
It can return fewer matches than requested even when other matches exist
farther down the ranking. The query tool accepts `top_k` from 1 to 100.

### Extensions

Use a separate collection for each embedding space. Equal dimensions alone do not establish model compatibility.

---

## Operations and Readiness

### Operational Requirements

Each query compares the query vector to every stored vector. Memory scales with the number and width of embeddings and the size of the metadata.

### Health and Observability

Track the returned count and dimensions. Avoid logging raw images or sensitive metadata.

### Security and Resource Limits

The creator checks every record, including all supplied vectors, before it
calls the embedder. Each record needs a unique, nonblank ID and exactly one
image or embedding. Use finite, nonzero vectors of the same width.

| Resource | Inclusive limit |
| --- | ---: |
| Records per collection | 10,000 |
| Dimensions per stored or query vector | 8,192 |
| Coordinates across all stored vectors | 4,000,000 |
| Metadata per record | 64 KiB |
| Metadata across the collection | 16 MiB |
| ID | 512 characters |
| URI | 4,096 characters |
| Direct `retrieve_by_vector` result count | 1 to 500 |

The coordinate budget is the record count multiplied by the vector width.
For example, 2,000 records with 2,000 coordinates each fit exactly. In a
mixed batch, a supplied vector establishes the width before any image is
embedded. For images alone, the first generated vector establishes it.
The tool stops at the first invalid embedding. Work already performed by
an embedder can still incur costs.

Metadata counts the UTF-8 bytes of compact JSON, including keys, quotes,
punctuation and escaping. An omitted object counts as `{}` (two bytes).
IDs and URIs count Unicode characters separately. Exceeding a limit raises
`ValueError` and leaves the previous snapshot available.

The plugin never fetches a URI. Choose a trusted embedder and bound raw
image bytes and decoded image sizes in your application. The embedder
controls image decoding and any external requests. These collection limits
do not cap the embedder's own memory use.

### Compatibility

Python `>=3.11,<3.16`. Queries use `retrieve_by_vector(vector, top_k=5)`.

---

## Verification

### Tests

From the repository root run `uv run --directory pkgs/50-community/swarmauri_tool_createimagevectorstore --package swarmauri_tool_createimagevectorstore pytest`.

### Certification Status

This community plugin has no external certification.

### Evidence

The [unit tests](tests/unit/) cover both README examples and the public tool contract.

---

## FAQ

### Why

**Why normalize?** Vector length should not determine the nearest image for cosine similarity.

### How

**How do I refresh a collection?** Supply the complete replacement in a new call. Pass the resulting store to your next query.

### When

**When do I need an embedder?** Only when a record supplies an image in place of a vector.

---

## Documentation and Related Packages

### More Documentation

The [query examples](../swarmauri_tool_queryimagevectorstore/docs/readme/) illustrate the retrieval interface.

### Related Packages

[QueryImageVectorStoreTool](../swarmauri_tool_queryimagevectorstore/) accepts this store and supports exact metadata filters.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tool_createimagevectorstore](https://pypi.org/project/swarmauri_tool_createimagevectorstore/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md). Include a minimal image or vector fixture and expected results with bug reports.

### Development Setup

From this directory run `uv sync --package swarmauri_tool_createimagevectorstore` followed by `uv run --package swarmauri_tool_createimagevectorstore pytest`.

### Notes for Maintainers

Re-render the examples after editing files in `docs/readme/`. Keep the entry point stable.

---

## Governance

### Ownership and Decision Making

Swarmauri maintainers review changes through the SDK pull request process.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md) and the [style guide](../../../STYLE_GUIDE.md).

### Lifecycle and Migration

This is the initial community implementation. No previous release needs migration.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createimagevectorstore/NOTICE) for attribution.
<!-- readme-standards:end notices -->
