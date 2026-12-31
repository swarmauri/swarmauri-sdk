# Independent watermark benchmark

See the [full 5,000-photo extension](FULL.md) for the updated invisible decoders, browser screenshots and combined transformations.

See the [standalone measurements and evaluators](METRICS.md) for the component catalog, evidence replay and extended study.

The default hybrid detector exceeded one false detection per million on CIFAR-10. Its two false positives both depended on the legacy six-byte CRC-16 compatibility path. The neural provider had zero false positives on the photos, but those samples are too small to verify a rate of one per million for photographs.

## Unmarked images

Any extracted payload counted as a positive, regardless of its value. Each input went through the full default detector, including all internal geometry attempts. SHA-256 of the rendered pixel bytes determined distinct inputs within each dataset. A repeated image counts once. No transformed versions of the same source were counted as additional negatives.

| Corpus | Distinct | Hybrid detections | Neural detections | Hybrid upper ppm | Neural upper ppm |
|---|---:|---:|---:|---:|---:|
| Quick, Draw! | 3,897,683 | 0 | 0 | 0.9464 | 0.9464 |
| CIFAR-10 | 60,000 | 2 | 0 | 120.406 | 61.479 |
| COCO validation | 5,000 | 0 | 0 | 737.504 | 737.504 |

The drawing pass processed 3,898,500 records. Excluding 817 repeated pixel arrays left 3,897,683 distinct inputs. Both providers met the one-per-million criterion for this drawing sample under the statistical model below.

For each corpus, each upper bound is a one-sided exact Clopper–Pearson limit at 97.5%. Bonferroni gives at least 95% simultaneous coverage for the two upper bounds within that corpus under the independent binomial model. The same allocation applies separately to the lower bounds. For zero detections, the upper bound is `1 − 0.025^(1/n)`. At least 3,688,878 independent negatives per detector are needed for an upper bound below one per million. The analysis does not assume the two detectors are independent.

The Quick, Draw! sample uses the first 11,300 bitmaps from each of 345 categories. Similar styles, repeated contributors and ordering may introduce dependence. The bounds are conditional on the binomial assumption. They do not certify performance on all images or deployment traffic. No pooling across image types or sizes was used.

### Hybrid false positives on CIFAR-10

The point estimate is 33.33 per million. The lower limit is 4.037 per million. In the concatenated binary batches, zero-based rows 9,593 and 17,151 returned `b4da22dfb67f` and `46bebbb12dff`. The first hit reproduced on the native grid. The second required geometry search. Both reproduced from the original files and disappeared in a diagnostic replay that disabled the legacy CRC-16 comparison only. The reported primary results include that comparison.

A useful next experiment is to make legacy decoding opt-in and repeat the false-positive test on fresh negatives. Removing the two observed hits alone cannot verify a new detector.

## Exact six-byte payload recovery

Each provider embedded a deterministic six-byte ID from the SHA-256 of the COCO file name. Both used default strength, four parity bytes, adaptive embedding and geometry search. We froze the SDK and model weights. Every row starts with the same marked RGB image for that provider. Success requires the entire ID to match.

| Condition, in processing order | Hybrid | Neural |
|---|---:|---:|
| Original | 5,000/5,000 | 5,000/5,000 |
| JPEG 70 | 5,000/5,000 | 5,000/5,000 |
| Half size | 4,997/5,000 | 4,973/5,000 |
| Off-center crop retaining 75% | 0/5,000 | 0/5,000 |
| Half size → JPEG 85 | 4,996/5,000 | 4,960/5,000 |
| Crop → JPEG 70 | 0/5,000 | 0/5,000 |
| Rotate 90° → JPEG 85 | 5,000/5,000 | 5,000/5,000 |
| Rotate 90° → half size → JPEG 85 | 0/5,000 | 0/5,000 |
| Crop → 75% scale → JPEG 85 | 0/5,000 | 0/5,000 |
| Rotate 5° → JPEG 85 | 0/5,000 | 0/5,000 |

All recovery failures were misses. No incorrect IDs were returned on the marked images. The current decoder tries right-angle rotations and individual resize corrections separately. It does not combine them or search arbitrary angles.

All 5,000 COCO validation photos were center-fitted to 320 × 320 RGB with Lanczos. The crop starts at x = 27 and retains 240 × 320 pixels. Scales apply to both dimensions using Lanczos. The 5° rotation uses bicubic interpolation with a fixed canvas and black fill. JPEG uses Pillow defaults except quality. The experiment covers these settings only.

| Image fidelity before transformation | Hybrid | Neural |
|---|---:|---:|
| Mean RGB PSNR | 43.49 dB | 42.63 dB |
| Images at or above 40 dB | 5,000 | 5,000 |
| Mean RGB SSIM | 0.9883 | 0.9866 |
| Images at or above 0.98 | 4,866 | 4,706 |

### Crop diagnostic

The default decoder searches for a shifted grid only when the shorter side is at least 272 pixels. A paired follow-up took the first 250 COCO files in sorted order, embedded at three square sizes and cropped to 75% width. Both providers gave the same counts.

| Original width | Retained width | Centered | Left offset 27 |
|---:|---:|---:|---:|
| 352 | 264 | 250/250 | 0/250 |
| 368 | 276 | 250/250 | 250/250 |
| 512 | 384 | 250/250 | 250/250 |

The diagnostic reuses photos and is excluded from the primary trial counts. The outcome explains why the previous 512-pixel benchmark did not expose this failure.

## Sources and reproducibility

- [Google Quick, Draw!](https://github.com/googlecreativelab/quickdraw-dataset) by Google, Inc., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Grayscale bitmaps resized from 28 to 128 pixels per side with bilinear interpolation.
- [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) by Alex Krizhevsky, Vinod Nair and Geoffrey Hinton. RGB images resized from 32 to 128 pixels per side with Lanczos. Training batches 1–5 followed by the test batch.
- [COCO 2017 validation](https://cocodataset.org/#download). The benchmark uses the JPEG files in val2017.zip. Image rights remain with the source owners.

The new datasets were separate from the earlier 40-image development benchmark and the synthetic network training. The comparison does not rule out semantic overlap or near-duplicates. The evidence includes identifiers and scores. It excludes the source images.

[Machine-readable summary](evidence/summary.json) includes dependency versions, provider source hashes, bounds and replay results. [Drawing manifest](evidence/draw-shards.json) and [CIFAR manifest](evidence/cifar-shards.json) include hashes of ordered image digests. [COCO trials](evidence/coco-trials.json.gz) and [crop trials](evidence/crop-trials.json.gz) contain compressed per-image JSON.

From the repository root in PowerShell, use a fresh cache directory for each changed version of the code or datasets. The scripts resume completed shards in the same cache. Only reuse a cache with identical inputs and providers. The report overwrites the evidence files. Select worker counts appropriate for the host.

```powershell
uv venv --python 3.12 pkgs/.wm-independent
$py = "pkgs/.wm-independent/Scripts/python.exe"
$env:WM_DATA = "$PWD/pkgs/.wm-independent/data"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
uv pip install --python $py -r tools/watermarks/requirements.txt
& $py tools/watermarks/fetch_independent.py
& $py tools/watermarks/independent.py draw 16
& $py tools/watermarks/independent.py photos 4
& $py tools/watermarks/crop_diagnostic.py
& $py tools/watermarks/independent_report.py
```
