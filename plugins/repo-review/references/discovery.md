# Collect repository evidence

## Python API audit

Use `discover_quality` with `audit_api` enabled. For example, place a reference
tree under `previous/` with the same package layout as the current review root.

```json
{
  "audit_api": true,
  "packages": ["client"],
  "modules": ["client/client/api.py"],
  "reference": "previous"
}
```

The audit discovers expectations from these sources.

| Dimension | Evidence and scope |
|---|---|
| Missingness | Manifest file declarations and typed markers |
| Consistency | Literal initializer version versus project version, or npm root metadata |
| Conformance | Python initializer compilation without executing the module |
| Correctness | Literal exports with explicit top-level bindings, advisory for dynamic APIs |
| Coverage | Parsed initializer and root imports from parseable Python fences in the declared README |
| Redundancy | Repeated names in a literal list or tuple assigned to __all__ |
| Drift | Export membership and public call signatures against the reference tree |
| Freshness | Age of a matching compilation receipt, default limit 86400 seconds |
| Verifiability | Caller attests that a separate compilation succeeded on identical bytes |

For the last two, pass `as_of` in Unix seconds and a `receipts` object keyed
by initializer path relative to the review root. Each entry contains
`sha256`, `observed_at` in Unix seconds, `passed` and `independent`. Use a
trusted runner outside the target. The scanner checks the digest and age.
It cannot authenticate who produced a receipt. Missing or mismatched evidence
requires inspection. See tools/review_bench/api_pilot.py for collection.

Use `expectation_counts` and `unmeasured` to identify gaps. A passing measured
subset does not prove runtime behavior. Dynamic exports can require review.
Supply changed Python paths in `modules` for signature comparison, including
defaults, annotations and decorators. Changes are advisory and can be intentional.
Use `packages: []` for a signatures-only review.

Call `discover_quality` to inspect a local snapshot without importing the project, executing a build or trusting a previous report. Keep the MCP process open across calls. The CLI accepts the same body on stdin.

```json
{
  "directory": ".",
  "packages": ["packages/client", "packages/server"],
  "align_version": true,
  "require_typed": true
}
```

The default package list is the selected directory. Pick package roots from the task, a workspace manifest or a narrow directory inventory. A monorepo root alone does not recursively scan its members. Use `review_repository` for explicit file, field and script requirements. The collector infers these additional checks from files it reads.

- Python project readme and license file references imply file presence checks. Use `declared_files=false` only for a projection where these files are intentionally out of scope.
- A single conventional flat or src import root allows static comparison of a top-level literal module version to project.version. Dynamic assignments may require inspection. Conditional fallbacks are excluded. Use align_version only when release policy requires this equality.
- A Typing :: Typed classifier makes the package-level py.typed marker relevant. The observation covers the source tree. Check the built wheel before recommending edits. Set require_typed for an explicit source-marker requirement.
- For package.json and an npm lockfile with a root packages record, compare name, version and individual entries in dependencies, devDependencies, peerDependencies and optionalDependencies. Findings identify the group and package without exposing spec values. Invalid maps require inspection. These checks compare declarations literally. They do not resolve ranges or regenerate the lockfile.
- Given `{"packages":[],"links":["docs/setup.md"],"candidates":["guide/setup.md"]}`, check the named literal link in the root README. A unique existing basename match is a candidate. Confirm its meaning before substituting it.

The result contains content digests, the inspected locations and, for supported complete observations, a snapshot for `evaluate_quality`. The digest identifies the observed inputs, not the Git commit. No reference earns independent verification from file presence. `evaluate=false` returns observations only. Unsupported roots, malformed inputs and incomplete inspections require investigation. Never use an empty report as proof. Coverage of Python parsing only means a scoped import root parsed.

Compare compatible snapshots with [quality comparisons](quality.md). For each actionable result preserve repository, revision, criterion, source path and line, target, expected and observed values, remediation and the verification command. Verify changes against current files before applying. Separate clean controls from the development queue.
