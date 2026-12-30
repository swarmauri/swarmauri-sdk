# Default Hybrid CRC migration and native-size negative benchmark

The mixed CUDA study finished on 2026-12-29 at 12:41 UTC. Both default readers met the one-per-million false-positive target for the sampled mixture. [Audited measurements](evidence/modern/mixed-full.json)

| Default reader | False positives / images | Observed ppm | One-sided 97.5% upper limit (ppm) |
| --- | ---: | ---: | ---: |
| Hybrid (legacy CRC-16 disabled) | 0 / 3,700,000 | 0 | 0.996994 |
| Neural | 0 / 3,700,000 | 0 | 0.996994 |

For each reader, the exact Clopper–Pearson bound is `1,000,000 × (1 − 0.025^(1/3,700,000))` ppm. Bonferroni gives at least 95% simultaneous coverage under independent binomial sampling of images. The readers share the same images. Neither the pilots nor the separate Wikimedia study contributed to these counts.

The sample comprised 3,482,497 iNaturalist images (94.12%), 108,756 COCO Train and 108,747 COCO Unlabeled. Of 3,710,714 attempts, 8,966 were duplicates, 1,028 had changed dimensions and 720 were too small. Native dimensions varied and 3,184,743 images had at least one megapixel. Related photos can be correlated. These limits do not establish rates for individual sources, arbitrary images, legacy mode or watermark recovery.

The read-only audit passed SQLite integrity checks, matched 3,700,000 distinct IDs and RGB digests to accepted attempts, and compared every exported row with SQLite. It checked frozen provider and runner hashes, pinned source ETags, exclusions and export fingerprints, and independently recomputed both limits. Original pixels were discarded after scoring and could not be rehashed. CUDA equivalence checks were empirical.

Recorded throughput averaged 29.95 paired images/s and reached 25.64/s over the final two hours. The run recovered from a memory failure after 1,281,832 accepted images and a later workstation sleep interval.

## Migration check

Hybrid now defaults to `legacy_crc16=False`. Enable `HybridWatermark(legacy_crc16=True)` only for migration. Both settings embed the same modern frames. Neural rejects the legacy option. The original CIFAR false positives came from a compatibility branch checked only after modern decoding failed. Removing this acceptance branch alone cannot turn a previous negative into a positive. A reader used for migration still has the old risk.

- [CIFAR-10](evidence/modern/cifar.json) covers all 60,000 previous 128 × 128 controls. The updated defaults yielded zero hits per provider. The old Hybrid reader produced two, and enabling legacy mode reproduced both. The new upper limit is 61.48 per million for each.
- [Matched COCO](evidence/modern/coco-matched.json) repeats the 5,000 previous 320 × 320 renderings. The [earlier COCO controls](FALSE_POSITIVES.md) and current defaults had zero hits for both providers. The 737.50 per million upper bound measures uncertainty.
- [Native COCO](evidence/modern/coco-native.json) retained 4,982 photos at their original dimensions. Eighteen were below the 224 px minimum. Both providers returned zero hits. The upper limit is 740.17 per million. The two COCO runs share source photos and must not be pooled.
- [QuickDraw](FALSE_POSITIVES.md) remains a prior small-image result. That study did not activate the full geometry search.

## Separate Wikimedia study

The [WIT training metadata](https://github.com/google-research-datasets/wit/blob/main/DATA.md) provides original URLs and image dimensions. The runner reads the shards in order. It accepts original Commons JPEGs and PNGs with both sides at least 224 pixels and area at most 4,194,304 pixels. This targets the full geometry search. Images over 32 MiB encoded, changed dimensions, redirects, unavailable files, unsupported formats and exact duplicate pixels are excluded. The exploratory Open Images download failed its original-file integrity check and contributed no observations.

The [streaming runner](wit_controls.py) requests at most two media files concurrently with a shared bandwidth limit and backs off on rate limits. It decodes the original raster to RGB at its encoded dimensions. No resizing, synthetic edits, crops or repeated source variants increase the count. The local database records metadata coordinates, digests and extracted IDs, without persisting downloaded images. Every nonempty result must reproduce before it is recorded. A hash over dimensions and RGB bytes deduplicates the inputs. Near duplicates and related photographers may still induce dependence.

Each detector gets a one-sided 97.5% exact Clopper–Pearson upper limit. The two upper limits jointly have at least 95% coverage under independent binomial sampling of inputs. At the fixed endpoint zero hits gives 0.9970 per million and one hit gives 1.5058 per million. A first hit therefore rules out certification at that endpoint for the affected provider. It does not by itself prove the population rate exceeds one per million. No early success claims. Results apply to this sampling frame, including its source and availability biases.

## Workstation handoff

The root is `pkgs/.wm-env/native-fp`. Preserve the frozen code, environment and cache. The job uses a single writer and a resumable SQLite database. It requires the workstation to be running and online. Daily checks are scheduled for 09:00 local time.

- Read `wit/progress.json` for the latest 25-image checkpoint, and `wit.log` and `wit.err` for activity. A rate-limit delay is not a failed job. The first 50-image pilot reused the same database. Ignore any pilot summary until the final summary reaches 3,700,000 samples.
- Query `wit/run.sqlite` read-only. Count samples and hits with `SELECT COUNT(*), COUNT(hybrid), COUNT(neural) FROM samples`. Use `SELECT state, COUNT(*) FROM attempts GROUP BY state` for exclusions. Join samples and audit by uid for metadata coordinates and hashes. Check the checkpoint profile against [the source fingerprints](evidence/modern/coco-native.json).
- A `wit/pause` marker requests a graceful stop. Never remove a manual pause automatically. On unexpected termination, diagnose it first and check `wit.pid` and the writer lock. If safe, run `tools/watermarks/resume_native.ps1` in PowerShell from the repository root. This starts the same frozen job using the existing checkpoint. No scheduled reboot startup is installed.
- On completion verify `wit/summary.json`, the SHA-256 of `wit/observations.csv.gz`, the SQLite counts and the exact bounds. Save a compact audited final summary under `tools/watermarks/evidence/modern` and update this report.

## Paired throughput pilot

The optional [throughput harness](throughput.py) uses the default Hybrid
and Neural readers. It shares common block preparation and registration,
keeps the two voting functions separate, and repeats any positive with
the regular SDK reader. CUDA uses double precision for Gaussian accumulation
and warp coordinates. Bicubic interpolation repeats in double precision
within 0.004 of a byte boundary. Check pixel and payload parity
with [the accelerator tests](test_paired.py) when changing dependencies.

On an RTX 4090 with 15 workers, the warm local validation pilot accepted
2,492 of 2,500 images at 89.56/s with in-memory SQLite. The first streamed
pilot accepted 998 of 1,000 from each of COCO Train and Unlabeled at
67.39/s combined, including network reads and disk commits. Four images
were too small. Accepted images averaged 277,295 pixels.

A second run restarted after 101 attempts and accepted 2,993 of the next
3,000 at 79.86/s. All 2,000 overlapping attempt records and all 1,996
overlapping sample records matched the first run. Across the 3,101
distinct attempts, each split supplied 1,547 accepted images and both
readers reported zero hits. Seven images were too small. These pilots
measure throughput on two splits of one dataset. Keep them separate
from the frozen Wikimedia study and exclude repeats from any inference.

From the repo root, use the benchmark Python environment and WM_DATA
from [the setup](INDEPENDENT.md). The following Windows example assumes
an NVIDIA driver supporting CUDA 12.9. Install optional tools separately.

```powershell
$gpu = "$PWD/pkgs/.wm-env/gpu"
uv pip install --target $gpu --no-deps cupy-cuda12x==13.6.0 fastrlock==0.8.4 nvidia-cuda-runtime-cu12==12.9.79 nvidia-cuda-nvrtc-cu12==12.9.86
$env:PYTHONPATH = "$gpu;$PWD/tools/watermarks"
$env:CUDA_PATH = "$gpu/nvidia/cuda_runtime"
$env:WM_NVRTC = "$gpu/nvidia/cuda_nvrtc/bin"
$env:PATH = "$env:CUDA_PATH/bin;$env:WM_NVRTC;$env:PATH"
$env:OMP_NUM_THREADS = $env:MKL_NUM_THREADS = $env:OPENBLAS_NUM_THREADS = "1"
$env:WM_TEST_CUDA = "1"
& $py -m pytest tools/watermarks/test_paired.py tools/watermarks/test_native.py
& $py tools/watermarks/throughput.py "$env:WM_DATA/val2017.zip" --stream --count 2000 --db "$env:WM_DATA/pilot.sqlite"
```

The validation ZIP supplies local worker warmup before timing. Omit
`--stream` to time local validation reads. Choose `--engine reference`
for separate CPU extraction or `--engine paired` for shared CPU work.
Use a separate database for each configuration. The streaming pilot reads
alternating entries from the beginning of both ZIPs via bounded HTTP
ranges, verifies member CRCs and discards image bytes. It targets prefixes
of the archives only. Run the same command again to resume at the last
commit or increase `--count` to extend it. This count includes exclusions.
Offsets and observations commit together every 100 attempts. The rate
on resume counts newly accepted images only.

## Completed mixed-source run

The speed condition was withdrawn. The [full runner](mixed_full.py)
collected exactly 3,700,000 accepted RGB digests for both default readers
using the batched CUDA configuration with 20 iNaturalist connections,
six decode threads and batches of ten. Keep the independent Wikimedia
study and all pilots separate. No early success or stopping for speed.

The [index builder](mixed_index.py) pins the metadata ETag and retains
compressed metadata ranges locally. It filters position-zero CC0 or CC-BY
JPEGs, excludes observations from both mixed pilot manifests, shuffles
blocks of 25,000 eligible entries deterministically and limits observers
to 1,000 entries. A unique observation and photo index supplies up to
about 4.25 million candidates. A COCO attempt occurs every 17 attempts
up to 225,000, alternating Unlabeled and Train after the 3,101 previously
used archive entries. The resulting mixture is nature-heavy. Dimension
changes, invalid files, unavailable images and duplicate RGB digests do
not count. No downloaded image files are retained. Distinct photos may
still be correlated. Interpret the statistical limits for this sampling
frame under the independence assumption.

### Monitoring and recovery

The local run directory is `pkgs/.wm-env/native-fp/mixed-full`. Check
`progress.json`, `full.log`, `full.err`, `index.log` and `index.err`.
The authoritative SQLite checkpoint is the JSON row in `run.sqlite`
table `checkpoint`. Every 100 attempts and on detections the runner
commits the results, iNaturalist sequence, both ZIP byte offsets and
history together. Estimate recent rate by differencing accepted counts
and elapsed seconds in `history`. The first deliberate checkpoint was at
127 attempts and 119 accepted. Resume from that point was verified.

Two-hour checks ended at completion. Never reset or mix databases.
The index worker normally exits once its queue has been filled. Use the
`pause` marker for a graceful stop and respect any existing manual pause.
Check both PID files and diagnose interruptions before running
`tools/watermarks/resume_mixed.ps1` from the repository root. It skips
live workers and uses the frozen files. Do not resume after an integrity
failure or access denial without resolving the cause. At the endpoint,
check `summary.json`, `observations.csv.gz`, the two provider hit counts
and the exact confidence limits against the database before reporting.

## Mixed-source pilot

| CUDA pilot | Workers | Attempts | Accepted | Seconds | Accepted/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Sequential metadata diagnostic](evidence/modern/mixed-diagnostic.json) | 15 | 600 | 544 | 91.75 | 5.93 |
| [Photographer-capped pilot](evidence/modern/mixed-pilot.json) | 12 | 1,200 | 1,192 | 154.64 | 7.71 |

The diagnostic used the first eligible records, with only eight observer
IDs in its manifest. For the second pilot, shuffle the first 150,000
eligible records with seed 703 and cap each observer at six. Use one
position-zero JPEG per observation with a CC0 or CC-BY license from the
[iNaturalist metadata](https://github.com/inaturalist/inaturalist-open-data/blob/main/Metadata/README.md).
Read the published original at its encoded dimensions. Exclude mismatches
with the manifest. This is dataset-native resolution, which may be less
than the camera resolution. The same side and area limits apply as in
the Wikimedia study. Interleave one COCO attempt per 17, alternating
Train and Unlabeled, to reflect the smaller supply of COCO images.
The resulting nature-heavy sample measures this workload only.

The second pilot scored 1,121 iNaturalist images from 320 contributors
and 71 COCO images. Eight dimension mismatches were excluded. Mean area
was 1.795 MP and 691 images were at least 1 MP. Neither reader detected
a payload. These pilots overlap and cannot establish a one-ppm bound.

Timing starts after metadata preparation and worker warmup, before
image fetching. It includes paired scoring, deduplication and disk commits.
The twelve successive 100-attempt windows ranged from 6.51 to 9.42/s.
Workers spent 97.9% of their aggregate wall time inside scoring, including
GPU waits. This is distinct from GPU utilization. A separate single-worker
comparison on three 2048 × 1536 images and one 1280 × 853 image took
10.071 seconds with paired CPU scoring and 4.223 seconds with profiled
CUDA scoring. All four records matched. GPU synchronization and readback,
Pillow resize, neural inference and coefficient projection were the
largest individual costs. Downloads were outside that comparison.

To repeat the capped pilot, use the CUDA setup above, a fresh folder
and the commands below. The public metadata changes over time. Preserve
the local manifest and its digest for comparisons.

```powershell
& $py tools/watermarks/mixed_pilot.py "$env:WM_DATA/mixed" "$env:WM_DATA/val2017.zip" --workers 12 --count 1200
& $py tools/watermarks/mixed_report.py "$env:WM_DATA/mixed" "$env:WM_DATA/mixed.json"
```

## Batched GPU screening

| Same manifest | Accepted | Seconds | Paired images/s | CPU replays |
| --- | ---: | ---: | ---: | ---: |
| [Previous mixed pilot](evidence/modern/mixed-pilot.json) | 1,192 | 154.64 | 7.71 | n/a |
| [Batch 8, 16 connections](evidence/modern/batch1.json) | 1,192 | 36.15 | 32.97 | 6 |
| [Batch 10, 20 connections](evidence/modern/batch2.json) | 1,192 | 33.57 | 35.51 | 6 |
| [Final batch 10, 20 connections](evidence/modern/batch3.json) | 1,192 | 33.23 | 35.88 | 6 |

All three reruns matched the previous pilot in both directions on all
1,200 attempt records and all 1,192 RGB digests, dimensions and payload
pairs. The earlier pilot used CUDA warps and deblurring with CPU voting.
Both readers had zero hits. Replays are candidate checks, not detections.
These are repeat measurements on the same data.

The final pass took 16.76 s inside GPU screening, 15.44 s waiting for
the input queue and 0.39 s waiting for CPU replay. Downloads run in
parallel with scoring. Separate download-only samples from the same
iNaturalist manifest delivered 31.9 to 38.4 MB/s at 8–40 connections.
The accepted encoded inputs alone require about 58.5 MB/s to sustain
60/s at this mix. The speed measurement is informational.

The [batch runner](batch_pilot.py) defaults to the regular CPU readers.
Only explicit `--engine cuda` loads CuPy. A missing CUDA runtime fails
the requested CUDA run. CPU decoding and RGB hashing overlap with a
single CUDA context shared across variable-size images. Images stay
at their source dimensions when passed to the detectors.

[DeviceBatch](device_batch.py) uses [CUDA kernels](screen.cu) for
resampling, geometry, phase estimation, the two selected Haar/DCT bands,
the Neural decoder, Hybrid votes and coherence reductions. The host
reads compact edge measurements, alignment energies and score bounds.
All 256 polarity shifts are screened on the shifted path. A possible
wrap of a neural input contributes up to two additional vote units.
The screen sends close calls back to both original readers at 0.348
for direct reads or 0.398 for recovery. The actual SDK acceptance
thresholds remain 0.35 and 0.4. Ties within 1e-6 in alignment energy,
nonfinite scores and potential positives also trigger CPU replay.
The CPU performs error correction, payload validation and repeat checks.
Only the default six-byte profiles are supported by this accelerator.

The [differential tests](test_device_batch.py) compare intermediate
pixels, phase, votes, coherence and payloads on clean, marked and
distorted controls. The numerical comparison uses absolute tolerances
of 2e-5 for normalized coefficients and 1e-4 for votes away from wraps.
On the first 12 iNaturalist originals of the saved manifest, maximum
absolute differences were 3.82e-6 for direct phase, 8.59e-6 for recovery
phase, 1.53e-5 for Hybrid votes and 1.71e-5 for Neural votes. Both
payloads and the pixel alignment matched on all 12. These are empirical
checks. Floating-point computations can differ across hardware and builds.

Use the environment above and keep the earlier pilot folder for comparison.
For CPU-only operation omit the GPU installation, CUDA variables,
`--engine cuda` and `--warmup`. Use fresh output folders.

```powershell
& $py -m pytest tools/watermarks/test_device_batch.py tools/watermarks/test_paired.py tools/watermarks/test_mixed_pilot.py tools/watermarks/test_native.py
& $py tools/watermarks/batch_pilot.py "$env:WM_DATA/batched" --manifest "$env:WM_DATA/mixed/manifest.txt" --engine cuda --warmup "$env:WM_DATA/val2017.zip" --batch 10 --connections 20 --workers 6 --count 1200
& $py tools/watermarks/mixed_report.py "$env:WM_DATA/batched" "$env:WM_DATA/batched.json" --baseline "$env:WM_DATA/mixed"
```

## Reproduction

Use the [benchmark setup](INDEPENDENT.md) with the local packages and WM_DATA. For new runs, use fresh directories. The last command starts a long-running network job.

```powershell
& $py tools/watermarks/cifar_regression.py "$env:WM_DATA/modern-cifar"
& $py tools/watermarks/cifar_regression.py "$env:WM_DATA/modern-coco" --coco
& $py tools/watermarks/native_controls.py coco "$env:WM_DATA/val2017.zip" "$env:WM_DATA/modern-native"
& $py tools/watermarks/wit_controls.py "$env:WM_DATA/wit-native" --workers 9
```
