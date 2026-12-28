# swarmauri_parser_camelot

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_parser_camelot</strong></p>
<p align="center">Extract ruled tables from PDF pages as Swarmauri documents using Camelot.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_parser_camelot/"><img alt="pypi: swarmauri_parser_camelot unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_parser_camelot%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_parser_camelot/"><img alt="pypi downloads: swarmauri_parser_camelot: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_parser_camelot%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/README.md"><img alt="README hits: swarmauri_parser_camelot" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_parser_camelot/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

`CamelotPDFParser` turns each ruled table in a text-based PDF into a separate Swarmauri `Document`.

### Why This Package

An invoice can contain several tables on one page. Keeping a document per table lets a caller retrieve line items separately from totals.

### When to Use

Use this parser for local PDF files or PDF bytes with selectable text and visible cell borders.

### Features

- Detect tables on every page with Camelot’s lattice parser.
- Render cell text without generated row or column labels.
- Track the zero-based table number across the file and the one-based page number.

### Non-Goals

The parser does not perform OCR, infer column types or join tables across pages.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and a local SDK checkout. Camelot uses PDFium and OpenCV for lattice detection.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_parser_camelot` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_parser_camelot` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_parser_camelot` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_parser_camelot
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/docs/readme/quick_start.py).

```python
from swarmauri_parser_camelot import CamelotPDFParser

parser = CamelotPDFParser()
print(parser.type)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `CamelotPDFParser`. No PDF or API key is needed to construct the parser.

---

## Usage

### Common Workflows

Call `print_tables(Path("order.pdf"))` with a local file. If the PDF is already in memory, pass its bytes directly to `parse()`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/docs/readme/usage.py).

```python
from pathlib import Path

from swarmauri_parser_camelot import CamelotPDFParser


def print_tables(path: Path) -> None:
    """Print each table with its original page and table number."""
    for document in CamelotPDFParser().parse(path):
        print("Page", document.metadata["page_number"])
        print("Table", document.metadata["table_number"])
        print(document.content)


# To inspect a local file, call print_tables(Path("order.pdf")).
```
<!-- readme-standards:end example.usage -->

### Configuration

The parser reads all pages in lattice mode. It takes no credentials or per-file settings.

### Error Handling

A valid PDF with no detected tables returns `[]`. Missing paths raise `FileNotFoundError`. Errors reading invalid PDFs propagate to the caller.

### Best Practices

Store the source file identifier alongside the returned metadata when indexing multiple PDFs. Table numbers restart at zero for each call.

---

## Package Boundary

### What It Owns

This package converts Camelot tables to documents. Camelot handles PDF rendering and table detection.

### Public API and Import Surfaces

Import `CamelotPDFParser` from `swarmauri_parser_camelot`. The `parse(data)` method accepts a local path as `str` or `Path`, or PDF `bytes`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.parsers` → `CamelotPDFParser` → `swarmauri_parser_camelot:CamelotPDFParser`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

No service client is required. The package uses `camelot-py`, `ParserBase` and the default Swarmauri `Document`.

### Protocol Consumers

Applications that consume `ParserBase` can use the parser directly or discover its entry point.

### Extensions

Use a separate parser for unruled tables or scanned pages that require OCR.

---

## Operations and Readiness

### Operational Requirements

Allow temporary disk space for PDF rendering. Processing time and memory use increase with page count and resolution.

### Health and Observability

Track parse errors separately from a successful call with zero tables.

### Security and Resource Limits

Restrict file access to trusted locations. Apply file size and page count limits before processing untrusted PDFs.

### Compatibility

Version 0.1.0 declares Python 3.11 through 3.15.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_parser_camelot --directory 50-community/swarmauri_parser_camelot pytest`.

### Certification Status

Planning release. No certification is claimed.

### Evidence

The [package tests](tests/unit/CamelotPDFParser_test.py) generate PDFs locally and verify table text, numbering, registration and serialization.

---

## FAQ

### Why

**Why is a page missing from the results?** Only detected tables produce documents. Pages without tables are skipped.

### How

**How do I trace a table back to its page?** Read `document.metadata["page_number"]`. The first page is 1.

### When

**When should I use a page parser instead?** Use a page parser when you need paragraphs and headings as well as tables.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_parser_camelot).

### Related Packages

[PyPDF2Parser](../swarmauri_parser_pypdf2/README.md) extracts page text. [FitzPdfParser](../swarmauri_parser_fitzpdf/README.md) combines text from the whole file.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_parser_camelot](https://pypi.org/project/swarmauri_parser_camelot/)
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

Install from a checkout while this community package is unpublished.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_camelot/NOTICE) for attribution.
<!-- readme-standards:end notices -->
