# One npm release-check repair

Run `python tools/review_bench/npm_pilot.py` from the repository root in an
environment with the editable Review toolkit and composite evaluator installed.
The command prints JSON. The measured run is in [the receipt](results/npm_pilot.json).
The archived collector in results/live supplies the original implementation.

The five starts per invocation cover baseline, two concurrent candidates,
reconciliation and verification through discover_quality. Both candidate edits
were authored in advance. Scope changes the field list and validates maps.
Detail changes the loop body to identify individual mismatches. A barrier
synchronizes their fixture runs in separate temporary directories.

Each of seven checks has weight one. Maximize the count of distinct newly
passing checks across compatible edits with no regressions. The two candidates
gain three and two disjoint checks. Together they reach the upper bound of
five gains. Both the composed implementation and the editable toolkit must
retain all gains. The final check compares Python syntax trees before dispatch.

The pilot allows zero model calls. The four legacy Codex launch paths refuse
execution because they cannot bound total input and output to 1,000 tokens.
The local counter resets on a new invocation. It is not a global spending cap.
The timer covers local evaluation and selection, excluding interpreter startup,
patch authoring and the separate regression suite. The same fixtures are reused.
This single repair cannot estimate developer speedup or model performance.
