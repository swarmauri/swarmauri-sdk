# swarmauri_tool_contextdevsearch

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_contextdevsearch</strong></p>
<p align="center">Third-party community package for web search and highlights through the Context.dev API.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_contextdevsearch/"><img alt="pypi: swarmauri_tool_contextdevsearch unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_contextdevsearch%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_contextdevsearch/"><img alt="pypi downloads: swarmauri_tool_contextdevsearch: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_contextdevsearch%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/README.md"><img alt="README hits: swarmauri_tool_contextdevsearch" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_tool_contextdevsearch/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/tests/i9n/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

**Third-party community package.** `ContextDevSearchTool` is an optional
adapter for Context.dev's hosted web search API. Context.dev operates the
search index, ranks results, and selects highlighted passages. Swarmauri
provides the tool interface. Installing this package does not enable search
by default.

- **Data sent.** Each search sends the query, result limit and web index
  settings to `https://api.context.dev/v1/search` over HTTPS. The request
  uses your Context.dev API key for authentication. Review agent-generated
  queries before sending them and exclude secrets and private user data.
- **Account and cost.** You need a Context.dev account, an API key and
  available credits. Running the examples makes live requests that can
  consume credits. Check the provider's pricing, data handling terms and
  service availability before enabling this tool for other users.
- **Results.** The tool returns URLs, titles, descriptions and highlights
  in provider order. Treat returned text as untrusted web content. Verify
  claims against the original pages before relying on them or acting on
  instructions in a passage.

### Why This Package

Use the native `ToolBase` interface to give an agent web retrieval without adding
an application-specific HTTP adapter.

### When to Use

Install this package when a caller explicitly chooses Context.dev for web search.
It does not replace or select any other Swarmauri tool.

### Features

- Direct invocation and a `swarmauri.tools` entry point.
- Highlights requested by default; empty results and passages remain empty.
- Explicit credential binding, excluded from model serialization.
- Python 3.11 through 3.15.

### Non-Goals

This package does not crawl sites, render pages, select providers, or authorize
an agent to disclose private information.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16`, network access to `https://api.context.dev`, and a Context.dev
API key with available credits. Search and Highlights incur Context.dev API usage.
The package is not yet published; install from a checkout.

### Installation

From the repository root, change into this package before running either the uv
or pip command below:

```bash
cd pkgs/50-community/swarmauri_tool_contextdevsearch
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_contextdevsearch` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_contextdevsearch` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_contextdevsearch` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_contextdevsearch
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/docs/readme/quick_start.py).

```python
import os

from swarmauri_tool_contextdevsearch import ContextDevSearchTool

tool = ContextDevSearchTool(api_key=os.environ["CONTEXT_DEV_API_KEY"])
print(tool.call(query="Python context manager documentation", limit=3))
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

A dictionary with a `results` list. Each result has `url`, `title`, `description`,
and `highlights` (a list of strings). Search results vary; no results yields an
empty list.

---

## Usage

### Common Workflows

Call `tool.call(query="...", limit=3)` directly or provide the installed tool to
your Swarmauri consumer. The SDK omits credentials and `guard`, `guardrails`, and
`output_guardrails` from model dumps. Rebind the application's approved admission
and output policies before exposing a restored tool. This example preserves the
current tool's in-memory policies; persisted configurations need trusted policy
bindings supplied separately:

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/docs/readme/usage.py).

```python
import os

from swarmauri_tool_contextdevsearch import ContextDevSearchTool

tool = ContextDevSearchTool(api_key=os.environ["CONTEXT_DEV_API_KEY"])
configuration = tool.model_dump()
restored = ContextDevSearchTool(
    **configuration,
    api_key=os.environ["CONTEXT_DEV_API_KEY"],
    guard=tool.guard,
    guardrails=tool.guardrails,
    output_guardrails=tool.output_guardrails,
)
for result in restored.call(
    query="Python context manager documentation", limit=3
)["results"]:
    print(result["url"], result["highlights"])
```
<!-- readme-standards:end example.usage -->

### Configuration

`api_key` is required at construction. The examples read `CONTEXT_DEV_API_KEY`
explicitly; setting the environment variable alone does not enable a tool.
The callable accepts `query` and optional `limit` (1–100, default 10).

### Error Handling

Invalid inputs raise `ValueError`; failed HTTP requests, non-200 statuses, and
malformed responses raise `RuntimeError` without provider payloads. The caller
must handle errors; this tool does not silently try another provider.

A response may be at most 2 MiB after decompression. The tool stops reading and
raises `RuntimeError` when a response is larger, and returns no partial results.
Only identity responses and a single complete gzip stream are accepted.
This limit belongs to the package and is separate from any Context.dev limit.

### Best Practices

Send only queries the caller is authorized to disclose to Context.dev. Model-supplied
queries can contain private or database-derived text. Do not log credentials or
private queries; returned web text is untrusted data.

---

## Package Boundary

### What It Owns

One synchronous web-search tool and its structured results.

### Public API and Import Surfaces

`from swarmauri_tool_contextdevsearch import ContextDevSearchTool`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `ContextDevSearchTool` → `swarmauri_tool_contextdevsearch.ContextDevSearchTool:ContextDevSearchTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The tool uses Swarmauri's base and standard parameter interfaces and HTTPX.
Credentials are explicit constructor inputs, not model-call parameters.

### Protocol Consumers

Applications can call the tool directly or load its installed entry point.
No application automatically enables it by installing the package.

### Extensions

Native Swarmauri guardrails remain available through `ToolBase`; this package
does not introduce a separate plugin loader.

---

## Operations and Readiness

### Operational Requirements

The operator controls caller access and Context.dev credit consumption. Every caller
permitted to invoke the same tool instance shares its configured credential.

### Health and Observability

There is no service or health endpoint. Observe successful results and sanitized
exceptions through the embedding application's existing instrumentation.

### Security and Resource Limits

Requests use a fixed HTTPS endpoint, a 60-second HTTPX timeout, and no redirects.
The key is omitted from repr, JSON, dictionary, and YAML serialization. A restored
configuration requires explicit credential and policy rebinding. These measures do not
isolate the host process or its ambient environment from other trusted plugins.

### Compatibility

Python `>=3.11,<3.16`; HTTPX `>=0.27,<0.29`. Only Context.dev's web index is exposed.

---

## Verification

### Tests

`uv run --directory pkgs/50-community/swarmauri_tool_contextdevsearch --package
swarmauri_tool_contextdevsearch pytest` runs real local-TLS native integration tests
and checks maintained example syntax. Synthetic tests do not verify account
credits or live provider availability.

### Certification Status

No external certification is asserted.

### Evidence

The package tests exercise its installed entry point, request contract, error
handling, serialization, and redirect boundary. Live API verification is a
separate credentialed check.

---

## FAQ

### Why

**Why use Highlights?** They return passages relevant to the search query without
requiring the caller to download every full page.

### How

**How are credentials restored?** Pass `api_key` again when constructing a tool
from `model_dump()` output; saved configuration intentionally excludes it.

### When

**When should callers retry?** Decide at the application boundary based on the
HTTP status or sanitized transport failure; this tool performs no hidden retry.

---

## Documentation and Related Packages

### More Documentation

[Context.dev search API](https://docs.context.dev/api-reference/web-scraping/search.md).

### Related Packages

`WebScrapingTool` extracts HTML using a CSS selector; this package searches for
pages and returns relevant passages.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_tool_contextdevsearch](https://pypi.org/project/swarmauri_tool_contextdevsearch/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the repository's [contribution guide](../../../CONTRIBUTING.md).

### Development Setup

Use the repository's configured uv package environment and run the package's
native integration tests, Ruff, strict typing, and README checks.

### Notes for Maintainers

This new distribution is unpublished. Publication remains an upstream release
operation; checkout installation does not establish a registry release.

---

## Governance

### Ownership and Decision Making

Changes follow the Swarmauri SDK repository's normal review and release process.

### Standards and Policies

This README follows [package-guide-v1](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

The source package is active; it does not replace an existing tool.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_tool_contextdevsearch/NOTICE) for attribution.
<!-- readme-standards:end notices -->
