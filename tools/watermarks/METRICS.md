# Watermark measurements and evaluators

See the [full 5,000-photo extension](FULL.md) for the updated invisible decoders, browser screenshots and combined transformations.

Each of the 52 measurements and seven evaluators below has its own distribution, import, entry point, examples and tests. [Scoring adapters](scoring.py) decode recorded observations and call these components directly. The benchmarks reuse the existing MeanMeasurement. WatermarkMeasurement remains a compatibility wrapper for the original seven metrics. TrustMark is only needed to generate new reference observations.

## How to use the packages

```python
from swarmauri_measurement_payloadrecovery import PayloadRecoveryMeasurement
from swarmauri_evaluator_watermark_robustness import WatermarkRobustnessEvaluator

trials = [(b"id", b"id"), (b"id", None), (b"id", b"xx")]
rate = PayloadRecoveryMeasurement().evaluate(trials)
result = WatermarkRobustnessEvaluator(thresholds={"recovery": 0.95}).evaluate(
    {"recovery": rate}
)
assert result.status == "fail"
assert result.observed["recovery"] == 1 / 3
```

Rates are fractions. Thresholds are inclusive and direction is defined per metric. A missing observation produces `unknown`. A composite fails on any failed required check, otherwise remains unknown if evidence is missing. The visibility and performance evaluators require caller-selected thresholds. Use the detection evaluator's interval method for the one-per-million claim.

```python
from swarmauri_measurement_falsepositiveconfidence import (
    FalsePositiveConfidenceMeasurement,
)
from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator

limits = FalsePositiveConfidenceMeasurement(alpha=0.025).bounds(0, 60_000)
assert WatermarkDetectionEvaluator().interval(*limits).status == "unknown"
```

## What changed in the benchmark

[Replay](replay.py) reproduced development and holdout scores for both SDK codecs and the TrustMark reference, all nine visible configurations on 5,000 images, the independent 100,000 marked trials, the crop diagnostic, and both control studies. Counts and verdicts must match exactly. Floating-point aggregates use a tolerance of 1e-12. Saved timing samples remain unchanged. The control replay verifies source files, deduplicates rendered image digests and rechecks reported hits. It does not rerun millions of negative extractions.

[Independent evidence](INDEPENDENT.md) remains the basis for the one-per-million decision. Both codecs cleared the bound on QuickDraw. Hybrid exceeded it on CIFAR-10 with two detections among 60,000 controls. The smaller zero-hit populations cannot establish the target.

## Extended study

[Per-image evidence, thresholds and verdicts](evidence/extended.json) come from [extended.py](extended.py). This exploratory sample reuses the first 16 sorted COCO validation files, fitted to 320 × 320. It is too small to establish population guarantees. All images use the same six-byte IDs as the larger study.

| Metric | Hybrid | Neural |
|---|---:|---:|
| Exact recovery, original | 16/16 | 16/16 |
| Additive Gaussian noise, σ = 4 | 16/16 | 16/16 |
| Gaussian blur, radius 1 | 16/16 | 9/16 |
| Simulated display resampling, 80% bilinear | 0/16 | 0/16 |
| Rotation, 5° | 0/16 | 0/16 |
| Perspective, amount 0.04 | 0/16 | 0/16 |
| Mean PSNR, dB | 43.59 | 42.73 |
| SSIM / MS-SSIM | 0.9882 / 0.9940 | 0.9866 / 0.9932 |
| LPIPS, SqueezeNet | 0.01260 | 0.01316 |
| Mean CIEDE2000 | 0.401 | 0.440 |
| Raw bit / byte error at σ = 9 | 0 / 0 | 0.112% / 0.893% |
| Initially damaged bytes corrected | No damaged bytes | 2/2 |
| Largest payload recovered on every input | 128 bits | 128 bits |
| Mean embed + extract, ms | 2.84 | 3.36 |
| Serial round trips per active second | 351.6 | 297.6 |

- Screen resampling is a proxy. The study used no physical screen capture. The five conditions use the defaults in the respective survival packages. The noise seed is fixed. The separate correction probe reads aligned, pre-correction codewords including framing and parity. Failed decoding receives no correction credit.
- Capacity probes tested 8, 48, 96 and 128 bits. The largest successful setting gives 0.00125 net bits per pixel. Repeat embeddings matched byte-for-byte. Cross-platform consistency is unknown pending a matching second OS report.
- Precision, recall, F1 and ROC AUC were 1 on 16 clean and 16 untransformed marked inputs per provider. ROC scoring uses mean absolute normalized native votes, a signal proxy with no probability calibration. The detector's binary decision includes its full search. The new sample's false-positive bounds are inconclusive.
- Every valid detached signature verified with its ephemeral test key. Wrong issuer names and single-pixel edits were rejected. This test covers the SDK's detached records.
- Timings use a monotonic clock and exclude scoring and I/O. Peak traced allocation during a separate repeat was about 4.32 MB for both codecs. This excludes untraced native memory. Hardware and package versions affect performance.
- Illustrative policies require 40 dB and 0.98 SSIM, 95% per transformation and original recovery, exact repeat and cross-platform agreement, 99% precision and recall, a 100 ms mean round trip and perfect provenance checks. Both composites fail robustness. These example limits are configurable.

### Visible configurations

OCR similarity uses normalized case-sensitive edit distance from SWARMAURI. RapidOCR reads a known region enlarged fourfold. The background trial deskews the first tile. Combined modes read the corner. This measures transcription given the position. It cannot establish human readability or blind logo localization.

| Configuration | OCR similarity | Occupied 4 × 4 grid cells | Tile uniformity |
|---|---:|---:|---:|
| background | 63.26% | 100.0% | 0.591 |
| corner bottom right | 99.38% | 12.5% | 0.000 |
| corner bottom left | 98.75% | 12.5% | 0.000 |
| corner top right | 96.81% | 12.5% | 0.000 |
| corner top left | 98.13% | 12.5% | 0.000 |
| both bottom right | 98.75% | 100.0% | 0.570 |
| both bottom left | 99.38% | 100.0% | 0.556 |
| both top right | 96.81% | 100.0% | 0.501 |
| both top left | 96.74% | 100.0% | 0.511 |

Uniformity uses one minus the coefficient of variation of changed-pixel coverage, floored at zero. Corner-only marks intentionally concentrate coverage. On a transparent calibration canvas with an opaque square logo, all corners had placement IoU 1 and all layers exceeded 99% opacity consistency. The example limits are 90% OCR similarity, 99% opacity consistency and, where applicable, 99% corner IoU and 90% regional coverage. Background alone failed OCR. See [the full visible benchmark](VISIBLE.md) for rendering cost and export and crop measurements.

## Reproduce

From the repository root, use the [independent setup](INDEPENDENT.md) for the data cache. Full replay requires the original shards and input cache. The extended run only needs val2017.zip in WM_DATA. Use a separate Python 3.12 environment for the optional CPU models. The first LPIPS run downloads SqueezeNet weights. Keep weights-only loading enabled.

```powershell
uv venv --python 3.12 pkgs/.wm-metrics
$py = "pkgs/.wm-metrics/Scripts/python.exe"
$env:WM_DATA = "$PWD/pkgs/.wm-independent/data"
uv pip install --python $py -r tools/watermarks/requirements.txt pytest
& $py tools/watermarks/replay.py
uv pip install --python $py --torch-backend cpu torch==2.9.1 torchvision==0.24.1 lpips==0.1.4 pytorch-msssim==1.0.0 rapidocr-onnxruntime==1.4.4
& $py -m pytest tools/watermarks -q
& $py tools/watermarks/extended.py --count 16 --output pkgs/.wm-metrics/local.json
```

For cross-platform evidence, run the same configuration on another OS and supply its output with `--other path/to/other.json`. The comparison checks file names, input pixel digests and payloads before comparing marked pixel digests. The script defaults to writing evidence/extended.json when no output path is provided.

## Package catalog

Each link includes inputs, units or thresholds, and executable examples.

| Class | Distribution and import |
|---|---|
| [WatermarkCompositeEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_composite/README.md) | `swarmauri_evaluator_watermark_composite` |
| [WatermarkDetectionEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_detection/README.md) | `swarmauri_evaluator_watermark_detection` |
| [WatermarkFidelityEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_fidelity/README.md) | `swarmauri_evaluator_watermark_fidelity` |
| [WatermarkPerformanceEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_performance/README.md) | `swarmauri_evaluator_watermark_performance` |
| [WatermarkProvenanceEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_provenance/README.md) | `swarmauri_evaluator_watermark_provenance` |
| [WatermarkRobustnessEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_robustness/README.md) | `swarmauri_evaluator_watermark_robustness` |
| [WatermarkVisibilityEvaluator](../../pkgs/40-standards/swarmauri_evaluator_watermark_visibility/README.md) | `swarmauri_evaluator_watermark_visibility` |
| [AcceptanceRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_acceptancerate/README.md) | `swarmauri_measurement_acceptancerate` |
| [BitErrorRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_biterrorrate/README.md) | `swarmauri_measurement_biterrorrate` |
| [BitsPerPixelMeasurement](../../pkgs/40-standards/swarmauri_measurement_bitsperpixel/README.md) | `swarmauri_measurement_bitsperpixel` |
| [BlurSurvivalMeasurement](../../pkgs/40-standards/swarmauri_measurement_blursurvival/README.md) | `swarmauri_measurement_blursurvival` |
| [CrossPlatformConsistencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_crossplatformconsistency/README.md) | `swarmauri_measurement_crossplatformconsistency` |
| [DeltaEMeasurement](../../pkgs/40-standards/swarmauri_measurement_deltae/README.md) | `swarmauri_measurement_deltae` |
| [DetectionConfidenceMeasurement](../../pkgs/40-standards/swarmauri_measurement_detectionconfidence/README.md) | `swarmauri_measurement_detectionconfidence` |
| [DistinctImageCountMeasurement](../../pkgs/40-standards/swarmauri_measurement_distinctimagecount/README.md) | `swarmauri_measurement_distinctimagecount` |
| [EmbeddingLatencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_embeddinglatency/README.md) | `swarmauri_measurement_embeddinglatency` |
| [ErrorCorrectionRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_errorcorrectionrate/README.md) | `swarmauri_measurement_errorcorrectionrate` |
| [ExportStrongCoverageMeasurement](../../pkgs/40-standards/swarmauri_measurement_exportstrongcoverage/README.md) | `swarmauri_measurement_exportstrongcoverage` |
| [ExtractionLatencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_extractionlatency/README.md) | `swarmauri_measurement_extractionlatency` |
| [F1Measurement](../../pkgs/40-standards/swarmauri_measurement_f1/README.md) | `swarmauri_measurement_f1` |
| [FailureCountMeasurement](../../pkgs/40-standards/swarmauri_measurement_failurecount/README.md) | `swarmauri_measurement_failurecount` |
| [FalsePositiveConfidenceMeasurement](../../pkgs/40-standards/swarmauri_measurement_falsepositiveconfidence/README.md) | `swarmauri_measurement_falsepositiveconfidence` |
| [FalsePositiveRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_falsepositiverate/README.md) | `swarmauri_measurement_falsepositiverate` |
| [IncorrectPayloadRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_incorrectpayloadrate/README.md) | `swarmauri_measurement_incorrectpayloadrate` |
| [IssuerVerificationRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_issuerverificationrate/README.md) | `swarmauri_measurement_issuerverificationrate` |
| [LPIPSMeasurement](../../pkgs/40-standards/swarmauri_measurement_lpips/README.md) | `swarmauri_measurement_lpips` |
| [MaximumRecoverablePayloadMeasurement](../../pkgs/40-standards/swarmauri_measurement_maximumrecoverablepayload/README.md) | `swarmauri_measurement_maximumrecoverablepayload` |
| [MeanDeltaMeasurement](../../pkgs/40-standards/swarmauri_measurement_meandelta/README.md) | `swarmauri_measurement_meandelta` |
| [MissRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_missrate/README.md) | `swarmauri_measurement_missrate` |
| [MSSSIMMeasurement](../../pkgs/40-standards/swarmauri_measurement_msssim/README.md) | `swarmauri_measurement_msssim` |
| [NoiseSurvivalMeasurement](../../pkgs/40-standards/swarmauri_measurement_noisesurvival/README.md) | `swarmauri_measurement_noisesurvival` |
| [OCRReadabilityMeasurement](../../pkgs/40-standards/swarmauri_measurement_ocrreadability/README.md) | `swarmauri_measurement_ocrreadability` |
| [OpacityConsistencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_opacityconsistency/README.md) | `swarmauri_measurement_opacityconsistency` |
| [PayloadRecoveryMeasurement](../../pkgs/40-standards/swarmauri_measurement_payloadrecovery/README.md) | `swarmauri_measurement_payloadrecovery` |
| [PeakMemoryMeasurement](../../pkgs/40-standards/swarmauri_measurement_peakmemory/README.md) | `swarmauri_measurement_peakmemory` |
| [PercentileMeasurement](../../pkgs/40-standards/swarmauri_measurement_percentile/README.md) | `swarmauri_measurement_percentile` |
| [PerspectiveSurvivalMeasurement](../../pkgs/40-standards/swarmauri_measurement_perspectivesurvival/README.md) | `swarmauri_measurement_perspectivesurvival` |
| [PlacementAccuracyMeasurement](../../pkgs/40-standards/swarmauri_measurement_placementaccuracy/README.md) | `swarmauri_measurement_placementaccuracy` |
| [PrecisionMeasurement](../../pkgs/40-standards/swarmauri_measurement_precision/README.md) | `swarmauri_measurement_precision` |
| [PSNRMeasurement](../../pkgs/40-standards/swarmauri_measurement_psnr/README.md) | `swarmauri_measurement_psnr` |
| [RecallMeasurement](../../pkgs/40-standards/swarmauri_measurement_recall/README.md) | `swarmauri_measurement_recall` |
| [RegionalCoverageMeasurement](../../pkgs/40-standards/swarmauri_measurement_regionalcoverage/README.md) | `swarmauri_measurement_regionalcoverage` |
| [RenderingLatencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_renderinglatency/README.md) | `swarmauri_measurement_renderinglatency` |
| [RepeatabilityMeasurement](../../pkgs/40-standards/swarmauri_measurement_repeatability/README.md) | `swarmauri_measurement_repeatability` |
| [ROCAUCMeasurement](../../pkgs/40-standards/swarmauri_measurement_rocauc/README.md) | `swarmauri_measurement_rocauc` |
| [RotationSurvivalMeasurement](../../pkgs/40-standards/swarmauri_measurement_rotationsurvival/README.md) | `swarmauri_measurement_rotationsurvival` |
| [ScreenshotSurvivalMeasurement](../../pkgs/40-standards/swarmauri_measurement_screenshotsurvival/README.md) | `swarmauri_measurement_screenshotsurvival` |
| [SignatureVerificationRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_signatureverificationrate/README.md) | `swarmauri_measurement_signatureverificationrate` |
| [SSIMMeasurement](../../pkgs/40-standards/swarmauri_measurement_ssim/README.md) | `swarmauri_measurement_ssim` |
| [StrongCoverageMeasurement](../../pkgs/40-standards/swarmauri_measurement_strongcoverage/README.md) | `swarmauri_measurement_strongcoverage` |
| [SuccessCountMeasurement](../../pkgs/40-standards/swarmauri_measurement_successcount/README.md) | `swarmauri_measurement_successcount` |
| [SymbolErrorRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_symbolerrorrate/README.md) | `swarmauri_measurement_symbolerrorrate` |
| [TamperDetectionRateMeasurement](../../pkgs/40-standards/swarmauri_measurement_tamperdetectionrate/README.md) | `swarmauri_measurement_tamperdetectionrate` |
| [ThroughputMeasurement](../../pkgs/40-standards/swarmauri_measurement_throughput/README.md) | `swarmauri_measurement_throughput` |
| [TileUniformityMeasurement](../../pkgs/40-standards/swarmauri_measurement_tileuniformity/README.md) | `swarmauri_measurement_tileuniformity` |
| [WatermarkContrastMeasurement](../../pkgs/40-standards/swarmauri_measurement_watermarkcontrast/README.md) | `swarmauri_measurement_watermarkcontrast` |
| [WatermarkCoverageMeasurement](../../pkgs/40-standards/swarmauri_measurement_watermarkcoverage/README.md) | `swarmauri_measurement_watermarkcoverage` |
| [WatermarkLatencyMeasurement](../../pkgs/40-standards/swarmauri_measurement_watermarklatency/README.md) | `swarmauri_measurement_watermarklatency` |
| [WatermarkRetentionMeasurement](../../pkgs/40-standards/swarmauri_measurement_watermarkretention/README.md) | `swarmauri_measurement_watermarkretention` |
