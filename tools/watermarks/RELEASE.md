# Watermark publication sequence

[Candidate versions and runtime edges](publication.json) list SDK dependencies in release order. Stage zero reuses the published typing package. Preserve manifest versions during release. Resolve each previous stage from PyPI in a clean environment before uploading a dependent distribution. The independent measurement branch can start after Base. The facade's optional standard extras belong to the broader SDK release.

| Stage | Distribution | Version |
|---|---|---|
| 0 | swarmauri-typing, already available | 0.11.3 |
| 1 | swarmauri-specs | 0.1.0 |
| 2 | swarmauri-core | 0.12.1 |
| 3 | swarmauri-values | 0.1.0 |
| 4 | swarmauri-base with optional watermark support | 0.12.1 |
| 5 | swarmauri-watermark-hybrid, swarmauri-watermark-neural, swarmauri-watermark-visible | 0.1.0 |
| 6 | [Pixelmark](https://github.com/swarmauri/pixelmark) from its own repository | 0.1.0 |
| 7 | 48 new measurements, four classification and throughput updates, and the benchmark mean helper | 0.1.0, 0.1.1 and 0.1.3 respectively |
| 8 | swarmauri-measurement-watermark | 0.1.0 |
| 9 | Seven watermark evaluators | 0.1.0 |
| 10 | swarmauri facade | 0.12.1 |

The SDK branch targets the 0.12 release line. Core and Base need the new contracts before providers can load. The four existing measurement packages use their upstream contracts. The benchmark converts boolean predictions to a ConfusionMatrix and passes elapsed time separately for throughput. Mean is a benchmark dependency. Pixelmark imports only the three providers directly and does not require the measurement suite.

## Family review

| Existing surface inspected | Reuse and gap | Decision |
|---|---|---|
| 10-interfaces/swarmauri_core/measurements and 20-bases/swarmauri_base/measurements, MeasurementBase, ScalarMeasurementBase | Numeric evaluation, no embedding contract | Reuse for measurements, including existing Precision, Recall, F1 and Throughput distributions |
| 20-bases/swarmauri_base/evaluators, StructuredEvaluatorBase and ThresholdEvaluatorBase | Criteria and aggregation over observations | Extend for policy decisions |
| 80-facades/swarmauri/swarmauri/interface_registry.py and plugin_citizenship_registry.py | Discovery and public paths, no shared image encoder or blind decoder | Register swarmauri.watermarks with WatermarkEmbedderBase and each concrete class |
| 10-interfaces/swarmauri_core/watermarks and 20-bases/swarmauri_base/watermarks | New image-in, image-out embedding and optional blind recovery | Hybrid quantization and Neural learned votes share DwtDctWatermarkBase. Visible overlays implement embedding only |

Hybrid and Neural must recover the same opaque ID after lossless pixel export without the original. Use the individual packages' docs/readme examples and the [paired regression](provider_parity.py). The Neural import moves to swarmauri_watermark_neural. Never resume a historical negative-control run against a changed provider fingerprint.
