# SDK blast radius report

The PR workflow runs `impact-report` independently on a GitHub-hosted runner after
the current-head check. It writes a job summary and uploads `sdk-impact.json`
for 14 days. The job is advisory. No other job consumes its result, and a failed
analysis cannot change the package matrix, test reuse, or required check.

## Replay a change locally

Run from the repository root with Python 3.12 and both commits available locally.

```sh
python -m scripts.impact --base origin/master --head HEAD --json sdk-impact.json
python -m scripts.impact --base "a688502fba^" --head a688502fba --json replay.json
```

The first command compares committed changes since the merge base. It ignores
uncommitted files. The second replays the vector store comparator removal.
Use `--summary report.md` to append Markdown instead of printing the summary.

## Read the evidence

- `direct` comes from the existing package selector using the head catalog and
  the Git diff under `pkgs/`, before test reuse.
- `modules` follows reverse imports from changed Python files, including files
  with only comments or formatting edits. Direct edits to package initializers
  also reach imports of child modules.
- `changed_symbols` compares ASTs without line numbers. Class headers and
  individual methods have separate fingerprints. Statements without a named
  definition contribute to their enclosing scope.
- `symbols` follows references, aliases, re-exports, inheritance and overrides.
  A method can also affect consumers of its enclosing class. Each package gets
  one shortest example path per graph. File and line references may belong to
  either revision because the graphs are combined to retain deleted edges.
- `additional` is the union of candidates still in the active head catalog,
  excluding direct packages. `module_only` highlights cases without a symbol
  path. Review these before considering any test selection changes.

## Limits

The analyzer reads Git blobs without running package code. It uses lexical
heuristics for annotations and aliases. Shadowing, computed imports, plugin
entry points, dynamic registration, runtime dispatch and generated code can
produce missing or spurious paths. A reference does not establish a failing
test. The union of both revisions can include paths spanning different versions.

`warnings` lists scan-wide uncertainties such as dynamic imports, wildcard
imports, duplicate module names and parse errors. `unmodeled_files` identifies
non-documentation changes under `pkgs/` outside the indexed Python files.
Repository-wide configuration outside that directory is out of scope.
An empty report cannot establish compatibility. Compare the report with
downstream test outcomes before using it to gate CI.
