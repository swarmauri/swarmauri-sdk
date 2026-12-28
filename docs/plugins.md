# Community tools

## Python source inspection

Both community plugins register under `swarmauri.tools` and inspect Python source without importing the modules.

### [CreateIndexTool](../pkgs/50-community/swarmauri_tool_createindex/README.md)

Pass a mapping of file labels to source text as `sources` to index declarations across modules.
Check `error` for a failed request and `errors` for individual parse failures.
Use the file label and qualified class name from the index to select a class for inspection.

Capability tags include `python`, `static-analysis` and `indexing`.

### [GetClassInfoTool](../pkgs/50-community/swarmauri_tool_getclassinfo/README.md)

Pass the selected module text as `source` and the bare or qualified name as `class_name`.
Check `error` before reading the class members and candidate references.
A matching name in another scope can refer to a different class.

Capability tags include `python`, `static-analysis` and `class-inspection`.

## Image vector storage

[CreateImageVectorStoreTool](../pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md) is a community plugin registered under `swarmauri.tools`.
Pass `records` to build an in-memory collection for cosine similarity search.
The creator validates the batch before embedding images. A failed replacement
preserves the previous collection. Pass the resulting `vector_store` to
[QueryImageVectorStoreTool](../pkgs/50-community/swarmauri_tool_queryimagevectorstore/README.md)
for ranked matches. See the [collection limits](../pkgs/50-community/swarmauri_tool_createimagevectorstore/README.md#security-and-resource-limits)
before preparing a batch.

Capability tags include `images`, `embeddings` and `cosine-similarity`.

## PDF table extraction

[CamelotPDFParser](../pkgs/50-community/swarmauri_parser_camelot/README.md)
registers under `swarmauri.parsers`. Pass a local PDF path or PDF bytes to
`parse()` to extract ruled tables across all pages. Each document contains
one table and its zero-based `table_number`.

Capability tags include `pdf`, `tables` and `camelot`.

## PDF page text

[PDFPlumberParser](../pkgs/50-community/swarmauri_parser_pdfplumber/README.md)
registers under `swarmauri.parsers`. Pass a local PDF path or PDF bytes to
`parse()` to extract the text of each page. Each document contains one page
and its one-based `page_number`.

Capability tags include `pdf`, `text-extraction` and `pdfplumber`.
