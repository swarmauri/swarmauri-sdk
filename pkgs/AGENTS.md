# Package family and placement review

These rules apply throughout the package tree in addition to the
[root contribution guide](../AGENTS.md).

## Before adding, extracting or renaming a standalone package

1. Describe the behavior, its callers and the contract they need. Separate
   runtime dependencies from development, example and test dependencies.
2. Search the [catalog](../index.toml), workspace manifests, package sources,
   entry points and facade registry. Look for equivalent responsibilities
   under other names. For each plausible family, trace its interfaces in
   10-interfaces, bases and mixins in 20-bases, default or generic
   implementations, and concrete variants across the kernel, standards,
   community and experimental layers. Record gaps explicitly.
3. Include a table in the PR or a linked repository design note with the
   candidate families, paths and symbols inspected, reusable behavior,
   missing behavior, and the decision for each. Explain whether the change
   extends an existing implementation, adds a variant, composes existing
   components or introduces a genuinely new abstraction.
4. Verify that the package name, catalog family and role, dependencies,
   registration and discovery agree with that decision. A new name,
   provider, transport, example or test setup alone does not justify a family.

Do not create a standalone package in a nonexistent family. Reuse an existing
family where its contract fits. Keep scenario wiring in 90-demos and shared
pytest fixtures in a plugin in 95-tests. Neither belongs in an SDK component
family just because several callers use it. SDK runtime dependencies must
not point into either layer.

## Required evidence for a new component family

Document the architectural justification in the repository and link it from
the PR. Identify the distinct responsibility and invariants. For each nearby
family explain specifically why extending its interface or base, adding a
variant, or composing existing components would be insufficient. Include
dependency direction, discovery, affected consumers and migration impact.

Deliver the complete family in the same change.

- Define the public interfaces in 10-interfaces with typed behavior contracts.
- Implement matching abstract bases in 20-bases and identify shared behavior.
- Supply a working default or generic implementation.
- Supply a second, materially different concrete variant. Explain what varies
  and what both implementations must guarantee.

Demonstrate both implementations through the same interface with runnable
examples and shared contract tests. Register discoverable components using
the existing entry point and facade conventions. Verify isolated package
tests, catalog ordering and discovery. An alias, stub, re-export or second
configuration of the same class does not demonstrate a variant.
