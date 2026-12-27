# Test placement

Do not use `scripts/tests/` for new tests or validation scripts.

Write new tests as pytest modules. Either of these approaches is valid.

- Add a test to the owning package’s `tests/` directory.
- Create or extend a standalone pytest plugin and place the test in its `src/` tree.

A plugin is useful when several packages share the same checks.

Do not create ad hoc scripts to run test assertions.
