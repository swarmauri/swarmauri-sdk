# False positives after the decoder update

This historical run had legacy CRC-16 enabled. See the [matched regression and native-size benchmark](NATIVE.md) for the current defaults.

**Both default detectors met the one-per-million target on 128 × 128 QuickDraw drawings. Hybrid failed on CIFAR-10. Neither detector has established the target for the expanded search on photographs.**

The [updated benchmark](FULL.md) and this rerun used the same six provider source files, verified by SHA-256. A fresh run processed 3,963,500 unmarked records per provider, or 7,927,000 extractions. Each call used the default six-byte payload, four parity bytes, strength 1, adaptive embedding configuration and geometry search. Any extracted ID counted as a positive.

| Dataset | Distinct inputs | Hybrid hits | Hybrid upper ppm | Neural hits | Neural upper ppm |
|---|---:|---:|---:|---:|---:|
| QuickDraw, 128 × 128 | 3,897,683 | 0 | 0.9464 | 0 | 0.9464 |
| CIFAR-10, 128 × 128 | 60,000 | 2 | 120.4062 | 0 | 61.4794 |
| COCO, 320 × 320 | 5,000 | 0 | 737.5038 | 0 | 737.5038 |

Hybrid's CIFAR-10 rate was 33.33 per million. Its lower bound of 4.0368 per million exceeds the target. Both positives reproduced at zero-based rows 9,593 and 17,151. The first appeared on the native grid. The second required geometry search. Disabling the legacy CRC-16 compatibility check for diagnostic replay eliminated both detections. The reported scores retain default compatibility.

## Interpretation

The existing protocol uses one-sided 97.5% exact Clopper–Pearson upper bounds. Bonferroni gives at least 95% simultaneous coverage for the two providers within one corpus under the independent binomial model. Lower limits use the same allocation separately. For zero hits, the upper bound is `1 − 0.025^(1/n)`. The smallest qualifying zero-hit sample is 3,688,878 distinct independent negatives per provider. The results were cross-checked with SciPy's two-sided 95% exact binomial interval, which has the same tail probabilities.

The original [input selection and sampling limitations](INDEPENDENT.md) still apply. Deduplicating rendered pixels excluded 817 repeated drawings. Repeating a benchmark on the same data provides a regression check and adds no independent observations to the previous study. Counts remain separate by corpus.

The 128 px inputs exercise default decoding but fall below the 144 px minimum for the additional search. The perspective branch starts at 224 px. Only the 5,000 COCO inputs exercise the full updated search here. At least 3,683,878 more comparable independent photographs with zero additional hits would be needed for the same bound if the existing sample qualifies. A fresh holdout would avoid reuse of development data.

## Evidence and reproduction

The [summary](evidence/updated-controls/summary.json) records source hashes, profiles, versions, bounds and replay details. The audit verified all ordered drawing and CIFAR pixel hashes against the earlier manifests and matched the file and pixel digest for each COCO image. A host pause occurred during the drawing run, so elapsed timestamps and shard durations should not be used to compare detector speed.

- [QuickDraw manifest](evidence/updated-controls/draw-shards.json)
- [CIFAR-10 manifest](evidence/updated-controls/cifar-shards.json)
- [Per-image COCO observations](evidence/updated-controls/coco.json.gz)

Use the [independent setup](INDEPENDENT.md) with the existing raw files in `WM_DATA`. Run from the repository root. The runner requires a new work directory so it cannot silently reuse previous inference results. The optional output path below preserves the recorded evidence.

```powershell
$run = Join-Path $env:WM_DATA "fresh-control-run"
& $py tools/watermarks/false_positives.py $run --workers 16
& $py tools/watermarks/false_positive_report.py $run --output "$run/report"
```
