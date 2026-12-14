# swarmauri_distance_cosine

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_distance_cosine</strong></p>
<p align="center">Deprecated standalone compatibility package for cosine distance.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_distance_cosine/"><img alt="pypi: swarmauri_distance_cosine" src="https://img.shields.io/pypi/v/swarmauri_distance_cosine?labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/pyproject.toml"><img alt="Source version: 0.11.0.dev4" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.11.0.dev4&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/pyproject.toml"><img alt="Layer: deprecated" src="https://img.shields.io/static/v1?label=Layer&amp;message=deprecated&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/README.md#lifecycle-and-migration"><img alt="Lifecycle: deprecated" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=deprecated&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_distance_cosine/"><img alt="Monthly PyPI downloads: swarmauri_distance_cosine" src="https://img.shields.io/pypi/dm/swarmauri_distance_cosine?labelColor=292421&amp;color=08704E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/README.md"><img alt="README hits: swarmauri_distance_cosine" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/tests/unit/test_readme_sources.py"><img alt="Tests: migration examples" src="https://img.shields.io/static/v1?label=Tests&amp;message=migration%20examples&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

**Deprecated.** The SDK plans to remove this compatibility wrapper from the workspace by `0.12.0`. Migrate to [swarmauri_similarity_cosine](https://pypi.org/project/swarmauri_similarity_cosine/) for cosine scoring. If your caller expects a distance, subtract the similarity from one.

### Why This Package

The wrapper keeps the `from swarmauri_distance_cosine import CosineDistance` import working for applications on the 0.11 series.

### When to Use

Keep this dependency only while migrating code that still uses the legacy `Distance` interface.

### Features

- `CosineDistance.distance(a, b)` returns smaller values for closer vectors.
- `CosineDistance.similarity(a, b)` returns larger values for closer vectors.
- The plural methods score a list of candidates in input order.

### Non-Goals

This package does not store vectors or select the top matches.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. Run the migration examples in the SDK workspace until `swarmauri_base>=0.11.3` is available on PyPI. The scoring example uses `swarmauri_similarity_cosine`. The ranking example also requires the updated base package.

The installation commands below are for maintaining the **legacy wrapper**.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add swarmauri_distance_cosine
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install swarmauri_distance_cosine
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add swarmauri_distance_cosine
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/docs/readme/quick_start.py).

```python
from swarmauri_similarity_cosine import CosineSimilarity

similarity = CosineSimilarity().similarity([1.0, 0.0], [2.0, 0.0])
distance = 1.0 - similarity
assert similarity == 1.0
assert distance == 0.0
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The two vectors point in the same direction. Their similarity is `1.0` and their distance is `0.0`. The example raises an assertion error if either value changes.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/docs/readme/usage.py).

```python
from swarmauri_base.vector_stores import VectorStoreRetrieveMixin
from swarmauri_similarity_cosine import CosineSimilarity

query = [1.0, 0.0]
candidates = [[0.0, 1.0], [2.0, 0.0], [-1.0, 0.0]]
scores = CosineSimilarity().similarities(query, candidates)
indices = VectorStoreRetrieveMixin.top_k_indices(scores, 2, descending=True)
assert indices == [1, 0]
```
<!-- readme-standards:end example.usage -->

### Configuration

For retrieval, the retrieval mixin ranks higher similarities first. Candidate 1 points along the query, candidate 0 is perpendicular, and candidate 2 points in the opposite direction. The top two indices are `[1, 0]`.

### Error Handling

The legacy wrapper returns distance `1.0` if either vector has a norm below `1e-10`. The replacement similarity method raises `ValueError` for these inputs or mismatched shapes. If you need the legacy fallback, check the norms before scoring.

### Best Practices

For a distance cutoff of `d`, accept similarity scores greater than or equal to `1 - d`. Test any stored thresholds before switching scoring methods.

---

## Package Boundary

### What It Owns

The package subclasses the 0.11 implementation in `swarmauri_standard.distances` to warn legacy callers.

### Public API and Import Surfaces

Import `CosineDistance` from `swarmauri_distance_cosine`. Its legacy methods take `Vector` objects. Pass their numeric `.value` arrays to `CosineSimilarity.similarity` when migrating.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.distances` → `CosineDistance` → `swarmauri_distance_cosine:CosineDistance`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The wrapper uses the distance implementation from `swarmauri_standard` and requires no injected services.

### Protocol Consumers

Callers using the legacy `Distance` interface can migrate individual score calculations independently of vector store ranking.

### Extensions

Pass similarity scores to `VectorStoreRetrieveMixin.top_k_indices` with `descending=True`. Pass distances with `descending=False`.

---

## Operations and Readiness

### Operational Requirements

Scoring runs locally. Supply two numeric vectors with matching dimensions.

### Health and Observability

Run tests with `-W default::DeprecationWarning` to locate callers still importing or constructing the wrapper.

### Security and Resource Limits

Limit vector dimensions and batch sizes at the application boundary. The plural methods evaluate each candidate.

### Compatibility

The wrapper depends on SDK packages below `0.12`. Importing the wrapper and constructing `CosineDistance` each emit a `DeprecationWarning`.

---

## Verification

### Tests

Run `python -m pytest tests/unit` in the package development environment to exercise the warning and both migration examples.

### Certification Status

This package has no external certification.

### Evidence

The [example tests](tests/unit/test_readme_sources.py) check score conversion and the order of retrieved candidates.

---

## FAQ

### Why

**Why does a perfect match change from 0 to 1?** The old distance measures separation. The new similarity measures alignment.

### How

**How do I keep distance scores?** Compute `1.0 - similarity` for nonzero vectors and retain ascending order.

### When

**When can I uninstall this package?** Remove it once all imports and entry-point consumers have migrated.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/swarmauri_distance_cosine/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/pyproject.toml) provide the supporting context for `swarmauri_distance_cosine`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_similarity_cosine](https://pypi.org/project/swarmauri_similarity_cosine/) computes cosine similarity.
- [swarmauri_base](https://pypi.org/project/swarmauri_base/) provides the ranking helper on `VectorStoreRetrieveMixin`.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_distance_cosine](https://pypi.org/project/swarmauri_distance_cosine/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md) and include a focused example or regression for changes to `swarmauri_distance_cosine`. Keep package behavior, its documented boundary, and its tests aligned.

### Development Setup

Work from the `pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_distance_cosine` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_distance_cosine` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_distance_cosine` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

- Preferred package: [swarmauri_similarity_cosine](https://pypi.org/project/swarmauri_similarity_cosine/)
- Import `CosineSimilarity` directly from `swarmauri_similarity_cosine`.
- Follow [Quick Start](#quick-start) for distance conversion or [Common Workflows](#common-workflows) for vector retrieval.

The wrapper remains in the pending migration layer until its final migration release is verified.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swarmauri_distance_cosine/NOTICE) for attribution.
<!-- readme-standards:end notices -->
