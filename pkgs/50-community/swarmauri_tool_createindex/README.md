# swarmauri_tool_createindex

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_createindex</strong></p>
<p align="center">Index declarations across a set of Python modules without importing them.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_createindex/"><img alt="pypi: swarmauri_tool_createindex unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_createindex%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_createindex/"><img alt="pypi downloads: swarmauri_tool_createindex: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_createindex%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/README.md"><img alt="README hits: swarmauri_tool_createindex" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_tool_createindex/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Index declarations across a set of Python modules without importing them.

### Why This Package

Inspect code that depends on packages you do not have installed. Return structured data that a caller can serialize as JSON.

### When to Use

Use this tool to locate a definition before reviewing a change or generating documentation.

### Features

- Look up a dotted path in the returned `index` dictionary.
- Retain repeated definitions in one file and across modules.
- Index methods, nested functions, classes and assignment targets in source order.

### Non-Goals

This index describes declarations in Python syntax. Imports, loop targets, function arguments, assignments to object attributes and dynamic bindings are outside its scope.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. This package is unpublished. Start in `pkgs/50-community/swarmauri_tool_createindex` in a checkout of the SDK.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_createindex` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_createindex` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_createindex` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_createindex
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/docs/readme/quick_start.py).

```python
from swarmauri_tool_createindex import CreateIndexTool

sources = {"queue.py": "class Queue:\n    def pop(self): ..."}
result = CreateIndexTool()(sources)
print(result["index"]["Queue.pop"][0]["line"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `2`.

---

## Usage

### Common Workflows

Supply a dictionary of file labels and Python source. Each key in `index` identifies
a path such as `Queue.pop` relative to its module. Each occurrence has a file,
kind and inclusive, one-based line range. Methods and functions also carry `async`.
Use `include_locals=False` to omit assignments inside functions. Definitions stay
visible. Class attributes are indexed even on classes nested in a function.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/docs/readme/usage.py).

```python
from swarmauri_tool_createindex import CreateIndexTool

sources = {
    "old.py": "limit = 10",
    "new.py": "limit: int = 20",
    "draft.py": "def work(",
}
result = CreateIndexTool().call(sources)
for declaration in result["index"]["limit"]:
    print(declaration["file"], declaration["line"])
print(sorted(result["errors"]))
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass `sources` and optionally `include_locals` to each call. The default includes local assignments.

### Error Handling

Check for `error` before reading `index`. An invalid request or an exceeded limit fails the whole call. A declaration nested too deeply to traverse also fails the whole call with a top-level `error`, and no partial index is returned. A module that cannot be parsed appears in `errors`. All valid modules remain searchable.

### Best Practices

Keep the source snapshot with your results. Line numbers change after editing the module.

---

## Package Boundary

### What It Owns

The plugin maps each qualified path to all of its declaration sites.

### Public API and Import Surfaces

Import `CreateIndexTool` from `swarmauri_tool_createindex` and pass a source mapping to the instance or its `call` method.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `CreateIndexTool` → `swarmauri_tool_createindex:CreateIndexTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The workflow supplies text. Swarmauri Core, Base and Standard supply the tool contract, registration and parameter models.

### Protocol Consumers

Agents and scripts can use the same `ToolBase` call interface. The returned dictionaries require no custom JSON encoder.

### Extensions

Combine independent batches by appending occurrence lists for each key.

---

## Operations and Readiness

### Operational Requirements

The tool parses one module at a time and holds its index in memory.

### Health and Observability

Count returned errors by input file at the caller. Avoid logging proprietary source.

### Security and Resource Limits

Use up to 100 modules, 2 MiB of total UTF-8 input, file labels of up to 512 characters and 10,000 entries. A qualified name is limited to 1,024 characters. Parse untrusted input in an isolated process with memory and CPU limits.

### Compatibility

Requires Python `>=3.11,<3.16`. Input syntax must be supported by the active interpreter.

---

## Verification

### Tests

From the repository root run `uv run --directory pkgs/50-community/swarmauri_tool_createindex --package swarmauri_tool_createindex pytest`.

### Certification Status

This community plugin has no external certification.

### Evidence

The [unit tests](tests/unit/) cover both README examples and the public tool contract.

---

## FAQ

### Why

**Why inspect source?** Imports can require unavailable services or trigger application startup.

### How

**How do I select a nested definition?** Supply the enclosing class and function names separated by dots.

### When

**What if a name is redefined?** The list retains every declaration in file and source order. Choose a file and line to disambiguate.

---

## Documentation and Related Packages

### More Documentation

See the [Python AST documentation](https://docs.python.org/3/library/ast.html) for the syntax understood by the parser.

### Related Packages

[GetMethodSignatureTool](../swarmauri_tool_getmethodsignature/) describes callable parameters and return types.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tool_createindex](https://pypi.org/project/swarmauri_tool_createindex/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md). Include a minimal source sample and the expected output with bug reports.

### Development Setup

From this directory run `uv sync --package swarmauri_tool_createindex` followed by `uv run --package swarmauri_tool_createindex pytest`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_createindex/NOTICE) for attribution.
<!-- readme-standards:end notices -->
