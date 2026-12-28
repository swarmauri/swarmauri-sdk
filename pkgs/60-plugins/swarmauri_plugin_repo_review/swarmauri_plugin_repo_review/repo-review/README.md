# Repo Review

Ask Codex to check a local checkout against the requirements of a particular task. Use the same installation across projects. The reviewed directory can be a docs folder, a Node app, a Python package or a mixed repository. It needs no Swarmauri files or dependencies.

## Try it in Codex

- "Use $review-repository to check apps/web for the build and test scripts our release job calls. Report the first blocker and the smallest fix."
- "Use $review-repository to check README.md and docs/setup.md. Stop once both files are confirmed present and nonempty."
- "Use $review-agent-work to compare this patch's evidence against the acceptance criteria."
- "Use $evaluate-missingness to measure missing fields in these records."

The skill translates project instructions and the task into explicit checks. The tool reads files and returns evidence. Codex can make authorized edits and rerun the same request. Keep behavior checks separate. A script can exist and still fail.

## Local setup

From the SDK checkout's `pkgs/` directory use a dedicated Python 3.11–3.15 environment and run `uv sync --package swarmauri_toolkit_review --extra mcp`. Put that environment's Scripts directory on Windows or bin directory on Unix on PATH before launching Codex. Verify `swarmauri-review review_repository --schema`. Add the SDK checkout as a local marketplace and install `repo-review@swarmauri-sdk`. Replace the former swarmauri-review plugin if installed. The underlying Python package and command names are unchanged.

Launch Codex at the intended target checkout. Check the MCP server's working directory, which bounds file access. Keep one stdio connection open for repeat calls. Alternatively use the CLI from any directory with a JSON body on stdin, as in this PowerShell example.

```powershell
'{"directory":"apps/web","scripts":["build","test"]}' | swarmauri-review review_repository --root .
```

## Portable checks

Send one of these bodies to `review_repository` inside the MCP `request` argument. The CLI takes the body directly. Choose requirements from the project's own contract.

| Goal | Body |
| --- | --- |
| Inventory recognized files in this directory | `{}` |
| Check a documented pnpm workspace layout | `{"required":["pnpm-workspace.yaml","pnpm-lock.yaml"]}` |
| Check a Python project name | `{"fields":[{"file":"pyproject.toml","keys":["project","name"]}]}` |
| Check a custom index and registry | `{"required":[".ssot/registry.json"],"fields":[{"file":"index.toml","keys":["schema_version"]}]}` |

Check a monorepo root and its relevant packages separately with `directory`. Inventory looks for conventional markers only. Missing optional files are normal. JSON and TOML object checks parse up to 2 MB per file. Named fields must be nonempty. Ordinary files, YAML and lockfiles get presence and size checks. Use project tools for registry semantics, dependency resolution, lock freshness or behavior.

- `inventory` lists observations without establishing requirements.
- `checked` confirms the requested static checks. Stop if that answers the question.
- `blocked` identifies a definite unmet requirement. Repair it when authorized and recheck.
- `inspect` flags evidence that needs a closer look, such as invalid or inaccessible metadata.

## Discover expectations

Use [automatic evidence collection](references/discovery.md) to derive checks from package declarations and compare them to repository files. For example, ask Codex to review Python package versions, typing declarations and declared document paths. Keep the verification scope explicit.

## Compare implementations

Use `$compare-revisions` with `evaluate_quality` to compare evidence across nine dimensions, identify exact regressions and find verified references. See [quality comparisons](references/quality.md) for the input contract.

## Specialized Python and SDK checks

For the SDK package policy send `{"package":"pkgs/40-standards/swarmauri_agent_missingness"}` to `review_package`. Keep saved reports outside the reviewed package.

For rollout discovery, keep one MCP connection open. Call `review_scope` with `{"request":{"discover":".","limit":100}}`. Narrow the relative directory for large trees. Each scan rereads Python files and project manifests. Inspect the paths, line numbers, omitted leads and unparsed files. Recheck after edits on the same connection. The scanner compares direct SDK entry points with static exports, consumer imports, existing first-class mappings and simple positive test assertions. It cannot infer every required registration, dynamic binding, helper assertion or behavioral requirement. Run the tests before claiming completion.

## Coverage-aware integration reviews

Use one MCP connection rooted at a trusted checkout. Select the smallest discovery directory containing both the consumers and the provider manifests. Paths in requests and findings are relative to that scope. The following examples are request bodies for review_scope.

- For a direct legacy import use `{"discover":".","focus":"migration","symbol":"Document"}`. Inspect the standalone root export and preserve local aliases. Without a symbol, discovery requires the legacy module basename to match the imported symbol.
- For a local uv binding use `{"discover":".","focus":"dependencies","consumer":"pkgs/example/pyproject.toml"}`. Use `"standalone":true` only with a named manifest known to be independent. Verify proposed relative paths against the target project name. A directory move can invalidate an existing path even if the dependency name stays the same.
- For a first-class rollout use `{"discover":".","require_public":true}` only when all selected entries must have first-class mappings.

On route=confirm verify the cited static match within the named scope. Use findings on route=review. On route=inspect continue with ordinary inspection and avoid injecting an empty or incomplete report. Unsupported tasks can bypass discovery entirely. An empty result is insufficient to certify readiness. Inspect dynamic exports, conditional sources and unsupported workspace patterns manually. The tool never installs dependencies or rewrites files.

The process retains up to 16,384 parsed file summaries keyed by filename and SHA-256 content digest. Each call reads current bytes and rebuilds ownership and workspace relationships from live paths. Deleted or moved files cannot contribute their old paths. Restarting the process clears the in-memory index. Dependency scans read only project manifests.

## Focused verification

For a scoped check, set `brief` to true. When present, the brief groups proposed edits, affected file lines and reference paths. Use the [focused verification procedure](references/verify-brief.md) to check the proposal independently before submitting it. A null brief means ordinary inspection is needed. The repository check and focused discovery do not run shell commands. Git-based scope selection requires Git. A successful shell exit on its own cannot establish correctness. Validate the content and results of changes.

For a named consumer requiring editable local development bindings add `"editable":["swarmauri_core","swarmauri_base"]` to a dependency request. Use `["*"]` for all local bindings only when required. Existing valid non-editable paths outside the requested scope remain untouched.
