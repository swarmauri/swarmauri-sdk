# BlastImpact advisory

The [workflow](../../.github/workflows/blastimpact.yml) reports potential
downstream impact for pull requests targeting `master`. It runs separately
from required checks. It cannot change the package matrix or skip tests.
The summary includes counts and revision identifiers. Dynamic imports,
registrations and incomplete dependency metadata can affect the estimates.

## Access and trust

The SDK runner policy must approve the current head of a same-repository
PR. Forks are excluded. The optional report runs on a GitHub-hosted runner
with read-only permissions and its own concurrency group.

The job installs only the SHA-256-pinned `blastimpact==0.1.0a2` wheel
from PyPI in a fresh Python 3.12 virtual environment. It needs no private
checkout or deploy key. It reads committed trees without importing SDK
packages and uses the wrapper and lockfile from the trusted base. If the
base predates the lockfile, it uses the pinned wheel's CLI and shows a
compact summary. It never substitutes the PR's wrapper or lockfile.

The job does not persist checkout credentials, upload evidence files or
provide outputs to other jobs. The raw report stays on the runner.

## Local report

Use Python 3.12 and an SDK checkout with both Git revisions. From the SDK
root, run the following in a fresh virtual environment.

```sh
python -I -m pip --isolated install --index-url https://pypi.org/simple \
  --only-binary=:all: --no-deps --require-hashes -r tools/impact/requirements.lock
python -I tools/impact/report.py --base origin/master --head HEAD \
  --summary ../impact-summary.md
```

The summary file is appended to on each run. Add `--json ../impact.json`
for package names, dependency paths and warnings. Keep that file local.
The optional `--external-site` argument reads installed distribution
metadata from a trusted local directory. CI leaves this option off.

When upgrading, verify the PyPI wheel digest against the release build.
Update the lockfile, the workflow's compatibility pin, the wrapper release
and this guide together. Run the checks with pytest, PyYAML and actionlint installed.

```sh
python -m pytest -q tools/impact
actionlint .github/workflows/blastimpact.yml
```
