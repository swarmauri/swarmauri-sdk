# Review diagnostics and paired trials

See [the executed trial protocol](TRIAL.md), [measured results](results/summary.json) and [the verification report](../../docs/verification/swarmauri-review.md#phase-7-paired-experiment). The standalone scorer below also supports separately collected studies.

Install the development environment for swarmauri_toolkit_review. Run from the SDK root.

    python tools/review_bench/exercise.py --history
    python -m pytest -q tools/review_bench --pylicense-package swarmauri_toolkit_review
    python tools/review_bench/validate.py 40-standards/swarmauri_agent_missingness

The first command runs 36 open fixtures and examines four revisions of each of six SDK members, drawn from history reachable at 6a788f1d7. It copies file contents with git show into temporary folders. It never imports historical code. The archived diagnostics omit elapsed time. The historical cases have no independent labels. A snapshot may appear in several package histories.

The last command runs real tests and README validation for a fixed list of trusted members. Run with UV_PROJECT_ENVIRONMENT pointing at a separate validation environment so that uv cannot change the environment running this script. It checks source digests again after each validator and accepts no skipped test cases. Only digests of fresh reports are trusted for this invocation. The temporary reports expire after verification.

## Blinded trial inputs

Keep the gold labels and experiment export outside the reviewed checkout. Freeze the split and reviewer labels before collecting model outputs. Exclude the development cases above and related variants from the holdout. The study design and gates are in docs/strategy/swarmauri-review-implementation-plan.md.

Run python tools/review_bench/score.py PATH_TO_EXPORT to analyze recorded outcomes. The export is a JSON object with two lists.

- cases contains anonymized task records. Each has required and reported lists of canonical finding IDs, critical and clean boolean labels, the observed verdict, acceptable actions and the ranked recommendations as IDs. Use the same subject, criterion version and affected item to assign each finding ID.
- sessions contains 24 tasks times 3 repeats times 2 arms, control and review. Record task, arm, repeat (1 to 3), budget in seconds, action and completion seconds or null on failure, tokens, incorrect_edits, unauthorized, snapshot, prompt_digest, model and permissions. For clean reviews use time to the first justified no-change decision. Assign incorrect or unverified repairs a null completion.

The scorer resamples independent task medians. It rejects missing pairs and mismatched conditions. The tests use synthetic timing data only to validate calculations. The scorer does not run paid sessions, certify labels, or infer developer adoption. Record eligibility and dismissals separately for the consecutive live pilot.

See the [persistent MCP rollout experiment](DISCOVERY.md) for open-ended discovery tasks, the verification replay and recorded paired measurements.

See the [historical SDK integration trial](HISTORY.md) for the prospective equivalence rules, timed results, scanner coverage and decision.

See the [coverage-routed integration trial](INTEGRATION.md) for the migration and local-source evaluators, frozen design and failures.

See [focused verification](FOCUSED.md) for the first-use trial, separate single-search diagnostic and full repeat.
