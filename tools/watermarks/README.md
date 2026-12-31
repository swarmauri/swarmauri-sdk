# Image watermark benchmark

[Release order and package architecture](RELEASE.md)

## Provider split regression

Install the three standalone providers with [the benchmark requirements](requirements.txt).
Hybrid and Neural inherit the optional `swarmauri_base.watermarks.DwtDctWatermarkBase`.
Use `from swarmauri_watermark_neural import NeuralWatermark` for the learned reader.
Visible remains independent. New runs fingerprint the shared implementation and each
provider separately. Use fresh output directories and keep the original code with
its historical checkpoints. The archived [negative controls](NATIVE.md) predate
the package split.

Set `WM_DATA` to the directory containing COCO 2017 `val2017.zip` and run
`python tools/watermarks/provider_parity.py` from the repository root.
The [pre-split baseline](evidence/provider-parity.json) records pixel hashes and
exact decoded bytes or misses for six seeded fixtures and the first ten sorted
validation JPEGs. Each reader gets one clean input and 20 marked conditions
per fixture. Visible uses nine placements. This regression check includes
simulated display changes and excludes browser capture. Exact pixels can depend
on Pillow, NumPy, SciPy and the local font environment.

## Earlier studies

See the [full 5,000-photo extension](FULL.md) for the updated invisible decoders, browser screenshots and combined transformations.

See the [standalone measurements and evaluators](METRICS.md) for the component catalog, evidence replay and extended study.

See the [visible watermark report](VISIBLE.md) for tiled patterns, corner labels and combined rendering.

See the [independent benchmark](INDEPENDENT.md) for the 5,000-photo transformation tests and multi-million-image false-positive evaluation. The small-sample results below cover earlier development inputs.

HybridWatermark and NeuralWatermark each recovered 520 of 520 six-byte IDs across 40 images and 13 conditions. TrustMark is a benchmark-only dependency imported by [reference.py](reference.py). Its CPU Q decoder uses default settings with rotation search off. The two SDK codecs search orientations internally. This comparison tests the configured workflows, including each decoder's search cost, without imposing equal inference budgets.

| Condition | Target | Hybrid | Neural | TrustMark Q |
|---|---:|---:|---:|---:|
| Original | 100% | 40/40 | 40/40 | 39/40 |
| Remove PNG text metadata | 100% | 40/40 | 40/40 | 39/40 |
| Lossless PNG encode | 100% | 40/40 | 40/40 | 39/40 |
| JPEG quality 85 | ≥99% | 40/40 | 40/40 | 36/40 |
| JPEG quality 70 | ≥95% | 40/40 | 40/40 | 35/40 |
| Half width and height | ≥95% | 40/40 | 40/40 | 39/40 |
| Three-quarter width and height | ≥95% | 40/40 | 40/40 | 39/40 |
| Rotate 90° | ≥95% | 40/40 | 40/40 | 0/40 |
| Horizontal mirror | ≥95% | 40/40 | 40/40 | 39/40 |
| Keep 75% area, centered | ≥90% | 40/40 | 40/40 | 39/40 |
| Keep 75% area, left edge | ≥90% | 40/40 | 40/40 | 39/40 |
| Keep 75% area, x offset 27 | ≥90% | 40/40 | 40/40 | 39/40 |
| Keep 75% area, y offset 21 | ≥90% | 40/40 | 40/40 | 39/40 |
| Mean RGB PSNR | ≥40 dB | 44.70 dB | 44.07 dB | 44.41 dB |
| Mean RGB SSIM | ≥0.98 | 0.9819 | 0.9803 | 0.9880 |
| Unmarked detections | ≤1 per million | 0/40 | 0/40 | 0/40 |

The black image failed TrustMark extraction before any transformation. At JPEG 70 the other misses were white, cell, gravel and grass. Both SDK codecs met the PSNR target on all 40 images. Hybrid met the SSIM target on 29 images and neural on 24. TrustMark met PSNR on 38 and SSIM on 35. Perceptual invisibility needs human review.

## Method

[benchmark.py](benchmark.py) reads 20 bundled scikit-image samples, three uniform colors and a gradient, then 16 distinct SDK images from assets and standard test fixtures. It center-fits RGB inputs to 512 Ã— 512. All three codecs receive the same first six bytes of SHA-256 of each sample name. The hash is a reproducible test ID. Applications should allocate unique IDs independently.

Each variant starts from the same marked output. The metadata test adds and removes a PNG text chunk, preserves IDAT and asserts exact pixel equality. JPEG uses Pillow defaults at the indicated quality. Both resizes use Lanczos. All crops retain exactly 75% of pixels. Quality compares the marked pixels with the original before transformations. SSIM uses scikit-image defaults with RGB channels averaged and a data range of 255.

[results.json](results.json) records versions, expected and recovered IDs, measurements and sample threshold verdicts. A null recovery indicates no recognized mark. A null false-positive verdict means insufficient evidence. Even with independent representative controls, zero in 40 gives a one-sided 95% upper bound of about 7.2%. A one-in-a-million bound would require at least 2,995,731 independent negatives with no detections.

The hybrid quantization step increased from 30 to 36 after four JPEG 70 misses in the development set. The SDK set was held out for that choice. Crop alignment was improved after observing both sets, so the final comparison needs independent replication. TrustMark uses the stock CPU Q model with BCH-5, default strength and a 13-bit application prefix. Detection measures this profile only. A payload or checksum alone cannot authenticate authorship.

## Reproduce from the repository root

Use Python 3.12 and a writable environment with network access for the initial Adobe model download. The following PowerShell commands use local SDK packages and CPU PyTorch. The benchmark overwrites results.json.

```powershell
$env:PYTHONUTF8 = "1"
uv venv --python 3.12 pkgs/.wm-env
uv pip install --python pkgs/.wm-env/Scripts/python.exe --torch-backend cpu -r tools/watermarks/requirements.txt trustmark==0.9.2
pkgs/.wm-env/Scripts/python.exe tools/watermarks/benchmark.py
```

Use the recorded dependency versions for close comparisons. Model downloads and inference can vary with the platform. The harness uses four PyTorch CPU threads. It does not measure latency, memory, arbitrary rescaling, screenshots, arbitrary-angle rotation or combined transformations.

## Independent training

[train.py](train.py) trains paired two-hidden-layer networks on synthetic normalized DCT phases and random bits. The networks learn residuals and bit logits with Gaussian channel noise, a distortion penalty and a quantization objective. Both SDK codecs share the Haar transform, block alignment and Reed–Solomon framing. The neural model does not train on any benchmark image or use external weights.

Run `pkgs/.wm-env/Scripts/python.exe tools/watermarks/train.py` to regenerate the bundled NumPy inference parameters. This overwrites `_weights.py`. Format that file with Ruff after generation. The seeded CPU run using PyTorch 2.16.0 produced 99.58% raw bit accuracy on 65,536 fresh synthetic phases without noise and 96.55% at a noise standard deviation of 0.16. These are coefficient-level checks. The table above uses end-to-end exact payload recovery.
