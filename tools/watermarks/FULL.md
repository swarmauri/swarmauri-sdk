# Invisible watermark recovery on 5,000 COCO photographs

The [fresh large-scale false-positive rerun](FALSE_POSITIVES.md) covers the final decoder sources. Both passed on QuickDraw. Hybrid failed on CIFAR-10. The extended search remains unverified at one per million.

This study compares the HybridWatermark and NeuralWatermark decoders on the same 5,000 distinct 320 × 320 RGB images from COCO 2017 validation. Each provider embedded the same six-byte ID per image using its default profile. Each row below represents 5,000 exact-ID checks per provider. The 21 conditions give 210,000 marked trials. The extension also includes 10,000 clean checks and 45,000 visible renders.

[Summary and evaluator decisions](evidence/full.json) · [Per-image evidence](evidence/full-trials.json.gz) · [Earlier 16-image study](METRICS.md) · [Earlier independent results](INDEPENDENT.md)

**Hybrid recovered 104,968 of 105,000 IDs (99.97%). Neural recovered 104,751 (99.76%).** Neither returned an incorrect ID. Both exceeded the example 95% recovery floor for each condition. Across the ten conditions shared with the previous 5,000-photo study, neither lost any previously successful IDs. Cross-platform agreement remains unmeasured, so the robustness and composite evaluators return unknown.

The largest remaining losses were rotation plus a display resize and JPEG for Hybrid (6 misses), and cropping plus a resize and JPEG for Neural (89 misses). The final deblurring step was reached on 414 Hybrid and 1,603 Neural marked trials.

### Search cost

A [separate single-process replay](verify_full.py) of the first 25 files with the installed final providers reproduced all 1,000 non-browser marked outcomes and 50 clean decisions. [Median and p95 extraction times](evidence/full-latency-ms.json) exclude transformation time. These small-sample timings differ from the concurrent full-run averages below.

| Median extraction time, ms | Hybrid | Neural |
|---|---:|---:|
| Native marked | 0.66 | 0.80 |
| Simulated display resize | 3.64 | 3.82 |
| Rotation | 2.93 | 3.08 |
| Blur | 0.75 | 0.86 |
| Perspective | 6.40 | 6.78 |
| Rotation → screen resize → JPEG 85 | 21.66 | 23.33 |
| Clean image, full search | 67.64 | 68.67 |

## What changed

Only decoding changed. The original quantizer, neural weights, framing and embedding remain intact. The decoder first tries the native grid. It then searches for distortion using image pixels alone. It has no original image, payload, transform label or transform parameters at extraction time.

- Border wedges estimate small rotations. Dark corners trigger additional angle candidates. The search also probes horizontal and vertical projective denominators of either sign and several resampling factors.
- The two providers share a fallback that projects luminance directly onto the Haar/DCT carriers. It compensates for amplitude loss, reduces the influence of large unstable coefficients and retries Reed–Solomon correction with low-confidence bytes marked as erasures. Modern frames must pass their CRC.
- If earlier attempts fail, up to three Gaussian deconvolution iterations run at native scale and after restoring an 80% display resize. This increases work on clean images and misses. Set `geometry=False` to use only the original native-grid decoder.

## How to interpret the evidence

- **Chrome screenshots** came from an offline headless browser. Each 320 px PNG was rendered at 256 CSS pixels at device scale 1 in a five-by-five grid. We captured each 1,280 px viewport as a PNG and extracted the known 256 px rectangles. This tests browser rendering and screenshot capture. Locating unknown images in desktop screenshots, arbitrary zoom, overlays and physical camera capture remain untested.
- **Screen resize** means Pillow bilinear downsampling to 80%. Stacked screen conditions use this simulation. The other conditions use Gaussian blur radius 1, Gaussian noise σ = 4 with fixed seed, bicubic 5° rotation with black fill, and a horizontal projective denominator of 1 + 0.04x/width. Crops retain 240 pixels starting at x = 27. Half and three-quarter scales use Lanczos. The [recipes](conditions.py) give the exact order.
- The geometry settings include candidates for the benchmark conditions. The same COCO images appeared in the earlier evaluation. These results describe known conditions on reused data. Performance on unseen geometry and datasets needs separate validation. Multiple edits of the same image do not create independent samples.
- The first paired table uses the original [5,000-photo trials](evidence/coco-trials.json.gz). The second uses the [16-photo extension](evidence/extended.json) and verifies identical marked pixel digests. There is no earlier 5,000-photo baseline for isolated blur, perspective, 5° rotation or screenshots.
- This run used a staged decoder update. The [refinement script](refine.py) verified the hash of the decoder before the final fallback. It kept every earlier nonempty result, re-extracted every missed transformation, and applied the final fallback to the previously negative controls. Chrome misses were recaptured and checked against their earlier pixel hashes. The evidence records the retried conditions. New runs can use the final decoder directly.
- The example robustness policy requires 95% exact recovery per condition, repeatability and cross-platform agreement. Cross-platform consistency is unknown because only Windows was measured. Unknown checks do not count as passes. The clean-control upper limit uses a one-sided 97.5% exact binomial bound per codec. The earlier multi-million-control study cannot establish the new search's false-positive rate on other image sizes.
- Image quality, capacity, verification, memory and timing follow the [extended protocol](METRICS.md). Timings cover successful native operations under concurrent worker load, excluding candidate search on damaged or clean inputs. Peak memory is traced allocation. Recognition of the visible label uses a known region. Coverage in the visible table is the fraction of occupied 4 × 4 grid cells.

<!-- results -->

## Exact payload recovery

| Condition | Hybrid | Neural |
|---|---:|---:|
| Original | 5,000 (100.00%) | 5,000 (100.00%) |
| Simulated screen resize, 80% | 5,000 (100.00%) | 4,994 (99.88%) |
| Chrome screenshot, 80% | 4,999 (99.98%) | 4,991 (99.82%) |
| Rotation 5° | 4,999 (99.98%) | 4,997 (99.94%) |
| Horizontal perspective 0.04 | 4,999 (99.98%) | 4,998 (99.96%) |
| Gaussian blur, radius 1 | 5,000 (100.00%) | 4,998 (99.96%) |
| Gaussian noise, σ = 4 | 5,000 (100.00%) | 5,000 (100.00%) |
| JPEG 70 | 5,000 (100.00%) | 5,000 (100.00%) |
| Half scale | 4,998 (99.96%) | 4,991 (99.82%) |
| Offset crop to 75% width | 5,000 (100.00%) | 5,000 (100.00%) |
| Half scale → JPEG 85 | 4,998 (99.96%) | 4,991 (99.82%) |
| Crop → JPEG 70 | 4,996 (99.92%) | 4,986 (99.72%) |
| Rotation 90° → JPEG 85 | 5,000 (100.00%) | 5,000 (100.00%) |
| Rotation 90° → half scale → JPEG 85 | 4,997 (99.94%) | 4,987 (99.74%) |
| Crop → 75% scale → JPEG 85 | 4,997 (99.94%) | 4,911 (98.22%) |
| Rotation 5° → JPEG 85 | 4,998 (99.96%) | 4,993 (99.86%) |
| Blur → JPEG 85 | 5,000 (100.00%) | 4,997 (99.94%) |
| Perspective → JPEG 85 | 4,998 (99.96%) | 4,996 (99.92%) |
| Screen resize → JPEG 85 | 4,999 (99.98%) | 4,991 (99.82%) |
| Rotation 5° → screen resize → JPEG 85 | 4,994 (99.88%) | 4,951 (99.02%) |
| Blur → screen resize → JPEG 85 | 4,996 (99.92%) | 4,979 (99.58%) |

- HybridWatermark had 32 missing and 0 incorrect IDs.
- NeuralWatermark had 249 missing and 0 incorrect IDs.

## Paired comparison on 5,000 images

Cells show exact recoveries before → after, with gains and losses on individual images.

| Condition | Hybrid | Neural |
|---|---:|---:|
| Original | 5,000 → 5,000 (+0, −0) | 5,000 → 5,000 (+0, −0) |
| JPEG 70 | 5,000 → 5,000 (+0, −0) | 5,000 → 5,000 (+0, −0) |
| Half scale | 4,997 → 4,998 (+1, −0) | 4,973 → 4,991 (+18, −0) |
| Offset crop to 75% width | 0 → 5,000 (+5,000, −0) | 0 → 5,000 (+5,000, −0) |
| Half scale → JPEG 85 | 4,996 → 4,998 (+2, −0) | 4,960 → 4,991 (+31, −0) |
| Crop → JPEG 70 | 0 → 4,996 (+4,996, −0) | 0 → 4,986 (+4,986, −0) |
| Rotation 90° → JPEG 85 | 5,000 → 5,000 (+0, −0) | 5,000 → 5,000 (+0, −0) |
| Rotation 90° → half scale → JPEG 85 | 0 → 4,997 (+4,997, −0) | 0 → 4,987 (+4,987, −0) |
| Crop → 75% scale → JPEG 85 | 0 → 4,997 (+4,997, −0) | 0 → 4,911 (+4,911, −0) |
| Rotation 5° → JPEG 85 | 0 → 4,998 (+4,998, −0) | 0 → 4,993 (+4,993, −0) |

## Paired comparison on 16 images

Cells show exact recoveries before → after, with gains and losses on individual images.

| Condition | Hybrid | Neural |
|---|---:|---:|
| Simulated screen resize, 80% | 0 → 16 (+16, −0) | 0 → 16 (+16, −0) |
| Rotation 5° | 0 → 16 (+16, −0) | 0 → 16 (+16, −0) |
| Gaussian noise, σ = 4 | 16 → 16 (+0, −0) | 16 → 16 (+0, −0) |
| Horizontal perspective 0.04 | 0 → 16 (+16, −0) | 0 → 16 (+16, −0) |
| Gaussian blur, radius 1 | 16 → 16 (+0, −0) | 9 → 16 (+7, −0) |

## Image quality, capacity and cost

| Metric | Hybrid | Neural |
|---|---:|---:|
| PSNR in dB | 43.49 | 42.63 |
| SSIM | 0.98832 | 0.98661 |
| MS-SSIM | 0.99419 | 0.99337 |
| SqueezeNet LPIPS | 0.01240 | 0.01305 |
| CIEDE2000 | 0.4034 | 0.4437 |
| Mean absolute normalized votes | 0.97993 | 0.94767 |
| Raw bit errors at σ = 9 | 0.0007% | 0.0155% |
| Raw byte errors at σ = 9 | 0.0057% | 0.1229% |
| Damaged bytes corrected | 100.00% | 96.51% |
| Largest payload always recovered, bits | 128 | 128 |
| Net capacity, bits per pixel | 0.001250 | 0.001250 |
| Precision | 1.00000 | 1.00000 |
| Recall | 1.00000 | 1.00000 |
| F1 | 1.00000 | 1.00000 |
| ROC AUC | 1.000000 | 1.000000 |
| Signature verification | 100.00% | 100.00% |
| Issuer verification | 100.00% | 100.00% |
| Tamper detection | 100.00% | 100.00% |
| Repeat embedding agreement | 100.00% | 100.00% |
| Mean embedding, ms | 5.831 | 6.471 |
| Mean native extraction, ms | 1.686 | 2.150 |
| Mean native round trip, ms | 7.517 | 8.621 |
| Native round trips per active second | 133.0 | 116.0 |
| Peak traced bytes | 4,318,780 | 4,318,548 |
| Native round trip p95, ms | 13.293 | 14.941 |

- HybridWatermark detected 0 IDs on 5,000 clean images. The upper limit is 737.50 per million.
- NeuralWatermark detected 0 IDs on 5,000 clean images. The upper limit is 737.50 per million.

## Visible watermark rerun

| Mode | OCR similarity | Contrast | Coverage | Uniformity |
|---|---:|---:|---:|---:|
| background | 77.66% | 0.0470 | 100.00% | 0.588 |
| corner bottom right | 98.12% | 0.2106 | 12.50% | 0.000 |
| corner bottom left | 98.34% | 0.2104 | 12.50% | 0.000 |
| corner top right | 97.64% | 0.2181 | 12.50% | 0.000 |
| corner top left | 97.63% | 0.2175 | 12.50% | 0.000 |
| both bottom right | 98.12% | 0.0599 | 100.00% | 0.570 |
| both bottom left | 98.52% | 0.0599 | 100.00% | 0.555 |
| both top right | 97.87% | 0.0604 | 100.00% | 0.496 |
| both top left | 97.66% | 0.0608 | 100.00% | 0.509 |

<!-- end results -->

## Reproduction

Use the [extended setup](METRICS.md) from the repository root with Python 3.12, the pinned CPU models, Chrome and the COCO archive in `WM_DATA`. Preserve the historical trial files. Use a fresh cache per software or data version. Each stage resumes its own completed batches of 25. The last three commands replace this study's evidence and tables.

```powershell
uv pip install --python $py playwright==1.66.0
$cache = "$env:WM_DATA/extended-reproduction"
& $py tools/watermarks/full.py invisible --workers 8 --cache $cache
& $py tools/watermarks/full.py visible --workers 3 --cache $cache
& $py tools/watermarks/browser_capture.py --cache $cache
& $py tools/watermarks/full.py report --cache $cache
& $py tools/watermarks/full_report.py
& $py tools/watermarks/verify_full.py
```

The benchmark stores identifiers, hashes, observed outputs and scalar measurements. Source images and screenshots stay out of the report. COCO source details and attribution are in the [dataset notes](INDEPENDENT.md#sources-and-reproducibility).
