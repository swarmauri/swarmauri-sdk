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
Build an in-memory image collection for cosine similarity search. Pass `records` to the creator and use `vector_store` with `QueryImageVectorStoreTool`.

Capability tags include `images`, `embeddings` and `cosine-similarity`.
