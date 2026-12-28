# swarmauri_tests_workflow

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tests_workflow</strong></p>
<p align="center">Inject isolated workflow credentials and scripted document models into pytest.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_workflow/"><img alt="pypi: swarmauri_tests_workflow unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tests_workflow%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/pyproject.toml"><img alt="Layer: tests" src="https://img.shields.io/static/v1?label=Layer&amp;message=tests&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_workflow/"><img alt="pypi downloads: swarmauri_tests_workflow: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tests_workflow%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/README.md"><img alt="README hits: swarmauri_tests_workflow" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/95-tests/swarmauri_tests_workflow/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Inject a local JWT issuer and a deterministic document model into pytest.

From this directory, exercise both fixtures with

```sh
uv run --package swarmauri_tests_workflow pytest docs/readme/quick_start.py docs/readme/usage.py
```

### Why This Package

Supply the same model behavior to several tests without sharing keys across invocations.

### When to Use

Use this when a workflow test needs signed tokens and deterministic tool calls.

### Features

Inject a local JWT issuer and a deterministic document model into pytest.

### Non-Goals

This example does not provision production accounts, keys or infrastructure.

---

## Getting Started

### Prerequisites

Python 3.11–3.15 and uv. Keep pytest plugin autoload enabled or load this plugin explicitly.

### Installation

Use the checkout command above to resolve sibling SDK packages. For pip, provide the matching wheels with `python -m pip install --find-links PATH_TO_WHEELS .`.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tests_workflow` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tests_workflow` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tests_workflow` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tests_workflow
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Request the model factory by name in a test. Pytest discovers the plugin through its pytest11 entry point.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/docs/readme/quick_start.py).

```python
def test_document_call(document_model_factory):
    model = document_model_factory("doc:123")
    call = model([], [])["tool_calls"][0]["function"]
    assert call["name"] == "ReadDocument"
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

Pytest collects the example and checks the ReadDocument call.

---

## Usage

### Common Workflows

Use `workflow_tokens` to receive a token service, key ID and issuer. Each test receives a new key.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/docs/readme/usage.py).

```python
def test_local_issuer(workflow_tokens):
    service, kid, issuer = workflow_tokens
    assert service and kid
    assert issuer == "https://reference.local"
```
<!-- readme-standards:end example.usage -->

### Configuration

Keep pytest plugin autoload enabled or load this plugin explicitly.

### Error Handling

Check the first exception and the prerequisites above. Use `uv sync` from the project folder to rebuild the environment.

### Best Practices

Use disposable data. Keep credentials out of the checkout.

---

## Package Boundary

### What It Owns

The plugin provides test-scoped model and credential factories. The caller assembles the workflow.

### Public API and Import Surfaces

Request `workflow_tokens` or `document_model_factory` as a test argument. The delegated invoker examples use the underlying helpers from `swarmauri_tests_workflow.local` in a development environment.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `pytest11` → `swarmauri_tests_workflow` → `swarmauri_tests_workflow`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

`swarmauri_base`, `swarmauri_keyprovider_local`, `swarmauri_base.key_providers`, `swarmauri_tokens_jwt`.

### Protocol Consumers

Package tests inject these values into their own workflow, service or invocation setup.

### Extensions

Keep provider configuration in the calling application.

---

## Operations and Readiness

### Operational Requirements

Install the plugin in the consuming package dev group alongside pytest and pytest-asyncio.

### Health and Observability

Both example tests should pass. Run `pytest --fixtures` to check plugin discovery.

### Security and Resource Limits

Use synthetic inputs. Never commit local secrets, service responses or run databases.

### Compatibility

Use the matching SDK checkout when resolving local dependencies.

---

## Verification

### Tests

Run `uv run pytest -q` from this directory.

### Certification Status

This example has no independent certification.

### Evidence

The [local tests](tests/unit/) describe the checks and assertions.

---

## FAQ

### Why

Why use a checkout? It selects the matching local SDK sources.

### How

How do I run it? Use `uv run --package swarmauri_tests_workflow pytest docs/readme/quick_start.py docs/readme/usage.py`.

### When

When should I rerun the tests? After changing the SDK dependencies or the example inputs.

---

## Documentation and Related Packages

### More Documentation

See the [test placement rules](../../../AGENTS.md#test-placement).

### Related Packages

See [project dependencies](pyproject.toml).

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tests_workflow](https://pypi.org/project/swarmauri_tests_workflow/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Pair changes to the example with a behavioral test.

### Development Setup

Use `uv sync` in this directory.

### Notes for Maintainers

Keep generated credentials out of fixtures and logs.

---

## Governance

### Ownership and Decision Making

SDK maintainers review changes to this example.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

This project is maintained in the SDK repository.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_workflow/NOTICE) for attribution.
<!-- readme-standards:end notices -->
