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

The analyzer stays in the private BlastImpact repository. The workflow
uses a dedicated read-only SSH deploy key registered only on BlastImpact.
The SDK Actions secret `BLASTIMPACT_READ_KEY` holds its private half.
Only the private checkout step receives the key. The access check receives
a boolean. Without the secret, the job records a skip. It also skips
when the SDK base revision lacks the wrapper, including the PR that first
introduces this workflow. Never substitute the PR version of the wrapper.

The workflow reads committed SDK trees without importing PR packages.
It checks out the analyzer at the full commit for `v0.1.0a1` and verifies
the revision before importing it. It does not persist checkout credentials,
upload evidence files or provide outputs to other jobs.

## Local report

Use Python 3.12, Git, an SDK checkout containing both revisions and a
separate, clean checkout of the private analyzer. Run from the SDK root.

```sh
git -C ../blastimpact worktree add --detach ../blastimpact-advisory-engine v0.1.0a1
python -I -S tools/impact/report.py --engine ../blastimpact-advisory-engine \
  --base origin/master --head HEAD --summary ../impact-summary.md
```

The summary file is appended to on each run. Add `--json ../impact.json`
for package names, dependency paths and warnings. Keep that file local.
The optional `--external-site` argument reads installed distribution
metadata from a trusted local directory. CI leaves this option off.

When upgrading, resolve the new tag to its commit and update the workflow
checkout, the wrapper's release and revision constants, and this example
together. Run the checks with pytest, PyYAML and actionlint installed.

```sh
python -m pytest -q tools/impact
actionlint .github/workflows/blastimpact.yml
```
