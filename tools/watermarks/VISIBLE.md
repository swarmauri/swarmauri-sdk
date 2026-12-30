# Visible watermark benchmark

See the [full 5,000-photo extension](FULL.md) for the updated invisible decoders, browser screenshots and combined transformations.

See the [standalone measurements and evaluators](METRICS.md) for the component catalog, evidence replay and extended study.

[Preview](evidence/visible-preview.png) · [Summary](evidence/visible.json) · [Per-image results](evidence/visible-trials.json.gz)

Each of 5,000 COCO 2017 validation photographs was rendered in nine configurations for 45,000 trials. The input pixels were checked by SHA-256 against the [independent benchmark](INDEPENDENT.md). Each image was center-fitted to 320 × 320 RGB with Lanczos. The visible label was SWARMAURI in white with a black outline. Tiling used 18% opacity at 30°, and the corner used 85% opacity. Sizes were 30% and 25% of the short side respectively. The pattern covers the frame without subject segmentation.

![Original and three modes](evidence/visible-preview.png)

The preview uses the local cityscape test fixture. The table uses the photos. Values are means except for median rendering time.

| Placement | Changed | Strong | Δ RGB | PSNR dB | SSIM | ms | Crop retained | Export strong |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Background | 8.93% | 3.52% | 12.2 | 34.67 | 0.9530 | 1.25 | 69.5% | 2.36% |
| Corner Bottom Right | 0.76% | 0.62% | 54.5 | 32.38 | 0.9888 | 0.86 | 50.1% | 0.88% |
| Corner Bottom Left | 0.76% | 0.62% | 54.4 | 32.40 | 0.9888 | 0.86 | 82.6% | 0.87% |
| Corner Top Right | 0.76% | 0.63% | 56.5 | 32.20 | 0.9885 | 0.86 | 50.1% | 0.89% |
| Corner Top Left | 0.76% | 0.63% | 56.4 | 32.22 | 0.9885 | 0.85 | 82.6% | 0.89% |
| Both Bottom Right | 9.61% | 4.11% | 15.5 | 30.33 | 0.9425 | 1.91 | 68.4% | 3.23% |
| Both Bottom Left | 9.64% | 4.13% | 15.5 | 30.33 | 0.9423 | 1.90 | 70.9% | 3.23% |
| Both Top Right | 9.68% | 4.15% | 15.7 | 30.22 | 0.9418 | 1.90 | 68.0% | 3.26% |
| Both Top Left | 9.49% | 4.08% | 15.8 | 30.23 | 0.9435 | 1.91 | 69.9% | 3.22% |

## How to interpret the measurements

- **Changed** counts pixels with any RGB difference. **Strong** counts pixels where one or more channels changed by at least 16 levels on the 0–255 scale. Both use the full frame as the denominator.
- **Δ RGB** averages absolute differences across channels on changed pixels. A high value can indicate a prominent mark on a small area.
- **PSNR and SSIM** compare clean and marked RGB images before export. Lower fidelity can be intentional for a conspicuous preview label.
- **ms** measures a call to apply, including compositing, with five concurrent worker processes and reusable text rasters. Timings exclude file handling and measurement. The JSON includes the 95th percentile.
- **Crop retained** measures the fraction of originally changed pixels that remain after a 240 × 320 crop starting at x = 27. It cuts 27 pixels from the left edge and 53 from the right. Retained fragments may be unreadable.
- **Export strong** compares separately exported clean and marked images at 160 × 160 after Lanczos resizing and JPEG quality 85. It uses the same 16-level threshold. Compression can spread changes outside the letters.

The thresholds describe signal strength. They are not human legibility scores. The visible renderer does not decode asset IDs, so blind recovery and false-positive targets do not apply. The trial covers default text styling. Logo transparency, alternate text and dimensions are tested separately in the package suite.

## Reproduction

Follow the [independent benchmark setup](INDEPENDENT.md) to install the measurement dependencies and populate WM_DATA with val2017.zip. Keep the COCO trial hashes in evidence. From the repository root, use the same environment and run these PowerShell commands.

```powershell

& $py tools/watermarks/visible.py
& $py tools/watermarks/visible_preview.py
& $py tools/watermarks/visible_report.py
```
