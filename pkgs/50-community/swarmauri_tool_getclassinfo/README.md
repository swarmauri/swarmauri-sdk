# swarmauri_tool_getclassinfo

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_getclassinfo</strong></p>
<p align="center">Describe a Python class, its members and source references without importing the module.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_getclassinfo/"><img alt="pypi: swarmauri_tool_getclassinfo unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_getclassinfo%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_getclassinfo/"><img alt="pypi downloads: swarmauri_tool_getclassinfo: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_getclassinfo%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/README.md"><img alt="README hits: swarmauri_tool_getclassinfo" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_tool_getclassinfo/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Describe a Python class, its members and source references without importing the module.

### Why This Package

Inspect code that depends on packages you do not have installed. Return structured data that a caller can serialize as JSON.

### When to Use

Use this tool to locate a definition before reviewing a change or generating documentation.

### Features

- Inspect direct base expressions, class keywords, decorators and the docstring.
- List class assignments, annotated fields, methods and nested classes in source order.
- Locate candidate reads of the class name and dotted attributes by line.

### Non-Goals

The tool inspects one module. It does not infer dynamic instance attributes, resolve aliases, execute decorators, or compute a runtime method resolution order.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. This package is unpublished. Start in `pkgs/50-community/swarmauri_tool_getclassinfo` in a checkout of the SDK.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_getclassinfo` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_getclassinfo` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_getclassinfo` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_getclassinfo
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/docs/readme/quick_start.py).

```python
from swarmauri_tool_getclassinfo import GetClassInfoTool

source = "class Item(Record):\n    price: int"
result = GetClassInfoTool()(source, "Item")
print(result["bases"], result["attributes"][0]["name"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `['Record'] price`.

---

## Usage

### Common Workflows

Use a bare class name for a module class or a unique local class. A dotted path such as
`Store.Item` selects a nested class. The `methods` entries retain property decorators, argument
lists, return annotations and async status. Each `references` entry marks a syntactic use of
the final name, including attributes such as `other.Item`. Review these candidates before
refactoring. A name can refer to another object in a different scope.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/docs/readme/usage.py).

```python
from swarmauri_tool_getclassinfo import GetClassInfoTool

source = """class Store:
    class Item:
        @property
        def price(self) -> int:
            return 10

item = Store.Item()
"""
result = GetClassInfoTool().call(source, "Store.Item")
if "error" in result:
    print(result["error"])
else:
    print(result["methods"][0]["decorators"])
    print(result["references"])
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass the source text and a name on each call. No environment variables or credentials are required.

### Error Handling

Check for `error` before using the result. Invalid syntax, absent names and ambiguous definitions produce an error. For ambiguous names, inspect the candidate paths and line numbers.

### Best Practices

Keep the source snapshot with your results. Line numbers change after editing the module.

---

## Package Boundary

### What It Owns

Class lookup, declaration metadata and candidate references are computed from a single syntax tree.

### Public API and Import Surfaces

Import `GetClassInfoTool` directly from `swarmauri_tool_getclassinfo`. Call an instance with `source` and `class_name`, or use its `call` method.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `GetClassInfoTool` → `swarmauri_tool_getclassinfo:GetClassInfoTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The workflow supplies text. Swarmauri Core, Base and Standard supply the tool contract, registration and parameter models.

### Protocol Consumers

Agents and scripts can use the same `ToolBase` call interface. The returned dictionaries require no custom JSON encoder.

### Extensions

Pass source from a separate loader if you need to inspect more than one file.

---

## Operations and Readiness

### Operational Requirements

Each invocation parses one module in memory using the current Python interpreter.

### Health and Observability

Count returned errors by input file at the caller. Avoid logging proprietary source.

### Security and Resource Limits

The tool checks the UTF-8 size of one module before parsing. It accepts up to
2 MiB (2,097,152 bytes), including comments and whitespace. A character can
occupy more than one byte.

The tool returns up to 10,000 candidate references in source order. On the
10,001st match it stops before sorting or rendering the references. Invalid
UTF-8, oversized source and excess matches each return only an `error`
message, without source text or partial class data. For example, an oversized
module returns `{"error": "Source exceeds 2 MiB."}`.

Parsing does not execute the input. Limit nesting in untrusted input because
the Python parser also consumes stack space.

### Compatibility

Requires Python `>=3.11,<3.16`. Input syntax must be supported by the active interpreter.

---

## Verification

### Tests

From the repository root run `uv run --directory pkgs/50-community/swarmauri_tool_getclassinfo --package swarmauri_tool_getclassinfo pytest`.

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

**When is a name ambiguous?** A bare name with several matches outside the module scope needs qualification. Repeated definitions at the same path require a narrower input.

---

## Documentation and Related Packages

### More Documentation

See the [Python AST documentation](https://docs.python.org/3/library/ast.html) for the syntax understood by the parser.

### Related Packages

[GetMethodSignatureTool](../swarmauri_tool_getmethodsignature/) describes callable parameters and return types.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tool_getclassinfo](https://pypi.org/project/swarmauri_tool_getclassinfo/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md). Include a minimal source sample and the expected output with bug reports.

### Development Setup

From this directory run `uv sync --package swarmauri_tool_getclassinfo` followed by `uv run --package swarmauri_tool_getclassinfo pytest`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getclassinfo/NOTICE) for attribution.
<!-- readme-standards:end notices -->
