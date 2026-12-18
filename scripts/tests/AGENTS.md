# Test placement

Do not use `scripts/tests/` for new tests or validation scripts.

Write tests as pytest test modules. Place them in one of these locations:

- For package-specific behavior, use the owning package’s `tests/` directory.
- For checks shared across packages, use the `src/` tree of a standalone pytest plugin.

Do not create ad hoc scripts to run test assertions.
