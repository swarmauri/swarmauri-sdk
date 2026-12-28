# Test placement

Do not use `scripts/tests/` for new tests or validation scripts.

Write new tests as pytest modules. The scope of the check determines where it belongs.

- **Package-specific tests** must live in the `tests/` directory of the package
  that implements the behavior under test.
- **Shared tests** must live in the `src/` tree of a standalone pytest plugin.
  Create or extend the plugin, enable it in every package that requires the
  check, and verify that each package's isolated pytest run executes the check.

Do not create ad hoc scripts to run test assertions.
