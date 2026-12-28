# swarmauri_parser_pdfplumber

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_parser_pdfplumber</strong></p>
<p align="center">Extract the text of each PDF page as a Swarmauri document using pdfplumber.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_parser_pdfplumber/"><img alt="pypi: swarmauri_parser_pdfplumber unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_parser_pdfplumber%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_parser_pdfplumber/"><img alt="pypi downloads: swarmauri_parser_pdfplumber: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_parser_pdfplumber%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/README.md"><img alt="README hits: swarmauri_parser_pdfplumber" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_parser_pdfplumber/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

`PDFPlumberParser` turns each page of a PDF into a Swarmauri `Document` with the page text and its page number.

### Why This Package

A PDF can store its text in any order. pdfplumber sorts the characters by their position on the page, so a footer written first still ends up after the body.

### When to Use

Use this parser for local PDF files or PDF bytes with selectable text when a search result or citation needs to point to a page.

### Features

- Extract the text of every page in the order it appears on the page, line by line.
- Return one document per page with a one-based page number.
- Read a local path or PDF bytes.

### Non-Goals

The parser does not perform OCR, detect columns or return tables as structured data. On a page with several columns, each line is read across all of them.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and a local SDK checkout. pdfplumber needs no system packages.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_parser_pdfplumber` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_parser_pdfplumber` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_parser_pdfplumber` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_parser_pdfplumber
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/docs/readme/quick_start.py).

```python
from swarmauri_parser_pdfplumber import PDFPlumberParser

parser = PDFPlumberParser()
print(parser.type)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `PDFPlumberParser`. No PDF or API key is needed to construct the parser.

---

## Usage

### Common Workflows

Call `print_pages(Path("report.pdf"))` with a local file. If the PDF is already in memory, pass its bytes directly to `parse()`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/docs/readme/usage.py).

```python
from pathlib import Path

from swarmauri_parser_pdfplumber import PDFPlumberParser


def print_pages(path: Path) -> None:
    """Print the text of each page and report pages without any."""
    for document in PDFPlumberParser().parse(path):
        print("Page", document.metadata["page_number"])
        print(document.content or "No selectable text")


# To inspect a local file, call print_pages(Path("report.pdf")).
```
<!-- readme-standards:end example.usage -->

### Configuration

The parser reads all pages with the default pdfplumber settings. It takes no credentials or per-file settings.

### Error Handling

Missing paths raise `FileNotFoundError`. Invalid or password-protected PDFs raise `pdfplumber.utils.exceptions.PdfminerException`. A page without selectable text returns a document with empty content.

### Best Practices

Store the source file identifier alongside the returned metadata when indexing multiple PDFs. Skip empty documents before embedding, or send those pages to an OCR component.

---

## Package Boundary

### What It Owns

This package converts pdfplumber pages to documents. pdfplumber handles PDF parsing and the layout of the text.

### Public API and Import Surfaces

Import `PDFPlumberParser` from `swarmauri_parser_pdfplumber`. The `parse(data)` method accepts a local path as `str` or `Path`, or PDF `bytes`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.parsers` → `PDFPlumberParser` → `swarmauri_parser_pdfplumber:PDFPlumberParser`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

No service client is required. The package uses `pdfplumber`, `ParserBase` and the default Swarmauri `Document`.

### Protocol Consumers

Applications that consume `ParserBase` can use the parser directly or discover its entry point.

### Extensions

Use a separate parser for tables or for scanned pages that require OCR.

---

## Operations and Readiness

### Operational Requirements

Processing time increases with the number of characters on a page. The parser releases the layout of each page before it reads the next one.

### Health and Observability

Track parse errors separately from a successful call whose documents are all empty, which usually means a scanned file.

### Security and Resource Limits

Restrict file access to trusted locations. Apply file size and page count limits before processing untrusted PDFs.

### Compatibility

Version 0.1.0 declares Python 3.11 through 3.15.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_parser_pdfplumber --directory 50-community/swarmauri_parser_pdfplumber pytest`.

### Certification Status

Planning release. No certification is claimed.

### Evidence

The [package tests](tests/unit/PDFPlumberParser_test.py) generate PDFs locally and verify page text, numbering, text order, registration and serialization.

---

## FAQ

### Why

**Why is the content of a document empty?** The page has no selectable text. It may be blank or a scanned image.

### How

**How do I trace text back to its page?** Read `document.metadata["page_number"]`. The first page is 1.

### When

**When should I use a table parser instead?** Use [CamelotPDFParser](../swarmauri_parser_camelot/README.md) when you need the rows and columns of ruled tables.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_parser_pdfplumber).

### Related Packages

[PyPDF2Parser](../swarmauri_parser_pypdf2/README.md) returns page text in the order stored in the file. [FitzPdfParser](../swarmauri_parser_fitzpdf/README.md) combines text from the whole file. [CamelotPDFParser](../swarmauri_parser_camelot/README.md) extracts ruled tables.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_parser_pdfplumber](https://pypi.org/project/swarmauri_parser_pdfplumber/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_parser_pdfplumber/NOTICE) for attribution.
<!-- readme-standards:end notices -->
