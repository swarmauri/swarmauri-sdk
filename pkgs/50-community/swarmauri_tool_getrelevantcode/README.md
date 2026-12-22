# swarmauri_tool_getrelevantcode

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_getrelevantcode</strong></p>
<p align="center">Find Python calls, definitions and references with their enclosing scopes and source lines.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_getrelevantcode/"><img alt="pypi: swarmauri_tool_getrelevantcode unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_getrelevantcode%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_getrelevantcode/"><img alt="pypi downloads: swarmauri_tool_getrelevantcode: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_getrelevantcode%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/README.md"><img alt="README hits: swarmauri_tool_getrelevantcode" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_tool_getrelevantcode/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Find Python calls, definitions and references with their enclosing scopes and source lines.

### Why This Package

Inspect code that depends on packages you do not have installed. Return structured data that a caller can serialize as JSON.

### When to Use

Use this tool to locate a definition before reviewing a change or generating documentation.

### Features

- Match a bare Python identifier or an exact dotted name across multiple source strings.
- Return the file label, enclosing class or function, line number, match kind and context.
- Keep hits from valid modules and identify files with parse errors.

### Non-Goals

This tool does not open files, import application code, infer receiver types or resolve aliases. A file label is only an identifier supplied by the caller.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. This package is unpublished. Start in `pkgs/50-community/swarmauri_tool_getrelevantcode` in a checkout of the SDK.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_getrelevantcode` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_getrelevantcode` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_getrelevantcode` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_getrelevantcode
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/docs/readme/quick_start.py).

```python
from swarmauri_tool_getrelevantcode import GetRelevantCodeTool

sources = {"job.py": "def job():\n    store.save(item)"}
result = GetRelevantCodeTool()(sources, "save")
print(result["matches"][0]["scope"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `job`.

---

## Usage

### Common Workflows

Supply a mapping from labels to Python source. A query such as `save` finds that name
in a definition, call or read, including attribute reads. Use `writer.save` for the
literal expression or `Writer.save` for the member declaration. Matches follow input
file order and then source order. The snippet includes two adjacent lines on each side
by default. Lines are one-based and inclusive.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/docs/readme/usage.py).

```python
from swarmauri_tool_getrelevantcode import GetRelevantCodeTool

sources = {
    "writer.py": "class Writer:\n    def save(self): ...",
    "worker.py": "def flush():\n    writer.save()",
}
result = GetRelevantCodeTool().call(sources, "writer.save", context_lines=1)
for hit in result["matches"]:
    print(hit["file"], hit["line"], hit["kind"])
    print(hit["snippet"])
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass a mapping of source text and a query on each call. No environment variables or credentials are required.

### Error Handling

Check `error` for invalid arguments, `errors` for modules that could not be parsed and `truncated` for incomplete results. A valid search with no hits has an empty `matches` list.

### Best Practices

Keep the source snapshot with your results. Line numbers change after editing the module.

---

## Package Boundary

### What It Owns

The plugin associates static Python name occurrences with their enclosing definitions and source windows.

### Public API and Import Surfaces

Import `GetRelevantCodeTool` directly from `swarmauri_tool_getrelevantcode`. Call an instance with `sources` and `query`, or use its `call` method.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `GetRelevantCodeTool` → `swarmauri_tool_getrelevantcode:GetRelevantCodeTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The workflow supplies text. Swarmauri Core, Base and Standard supply the tool contract, registration and parameter models.

### Protocol Consumers

Agents and scripts can use the same `ToolBase` call interface. The returned dictionaries require no custom JSON encoder.

### Extensions

Feed source snapshots from a file loader or a version control client.

---

## Operations and Readiness

### Operational Requirements

Each invocation parses the submitted modules in memory with the current Python interpreter.

### Health and Observability

Count returned errors by input file at the caller. Avoid logging proprietary source.

### Security and Resource Limits

Parsing does not execute the input. Limit the size and nesting of untrusted source before parsing. The tool accepts up to 100 files and 2 MiB of UTF-8 source, with at most 100 matches and 256 KiB of snippet text. Choose 0–8 context lines.

### Compatibility

Requires Python `>=3.11,<3.16`. Input syntax must be supported by the active interpreter.

---

## Verification

### Tests

From the repository root run `uv run --directory pkgs/50-community/swarmauri_tool_getrelevantcode --package swarmauri_tool_getrelevantcode pytest`.

### Certification Status

This community plugin has no external certification.

### Evidence

The [unit tests](tests/unit/) cover both README examples and the public tool contract.

---

## FAQ

### Why

**Why inspect source?** Imports can require unavailable services or trigger application startup.

### How

**How do I select a nested definition?** Supply its enclosing classes and functions separated by dots.

### When

**When should I qualify a query?** Use dotted names to omit unrelated receivers with the same member name.

---

## Documentation and Related Packages

### More Documentation

See the [Python AST documentation](https://docs.python.org/3/library/ast.html) for the syntax understood by the parser.

### Related Packages

[GetMethodSignatureTool](../swarmauri_tool_getmethodsignature/) describes callable parameters and return types.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tool_getrelevantcode](https://pypi.org/project/swarmauri_tool_getrelevantcode/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md). Include a minimal source sample and the expected output with bug reports.

### Development Setup

From this directory run `uv sync --package swarmauri_tool_getrelevantcode` followed by `uv run --package swarmauri_tool_getrelevantcode pytest`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_getrelevantcode/NOTICE) for attribution.
<!-- readme-standards:end notices -->
