# Base classes outside ComponentBase and mixins

The [class inventory](base-assessment.csv) reviews all 55 top-level declarations outside the component hierarchy and named mixins at the merge of #6574. Each row links to the reviewed source. Named imports count only explicit absolute imports from base in active runtime Python files. Relative imports, re-exports and dynamic lookups require separate review. An empty cell does not establish that a class is unused.

## Proposed decisions

| Decision | Count | Meaning |
| --- | ---: | --- |
| Keep | 41 | Shared exceptions, runtime bindings and infrastructure have a defined role in base. |
| Refactor | 7 | Clarify runtime bindings, separate the observer root from logger injection, and align measurement helpers with their use as mixins. |
| Move | 3 | Move provider-specific exceptions, SQLite persistence and timing to their consumers or shared support. |
| Register | 4 | Give the synchronous session proxy and the three logging families a single ComponentBase identity. |

These are proposals. The logging families already register under ObserveBase. First break the import cycle from ComponentBase through LoggerMixin to LoggerBase. Preserve subtype resolution, private session handles, existing serialization and non-recursive logger construction. Exercise alternate implementations of shared behavior before extracting any more methods from family bases.

## Migration order

1. Remove frame retention and printing from IndexErrorWithContext. Check exception chaining and the legacy import.
2. Move elapsed-time measurement and SQLite persistence only after verifying package order and avoiding dependency cycles. Test atomic revision conflicts in both stores.
3. Rename live plan bindings separately from the portable values. Exclude credentials and callbacks from public connection data.
4. Check pairwise method resolution and feature parity on legacy and modern providers before introducing mixin aliases.
5. Migrate session and observer identities with registry, serialization and lifecycle tests. Keep DynamicBase below ComponentBase.
