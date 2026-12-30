"""Small paired extension. Run separately from the frozen large study."""

import argparse
from dataclasses import asdict
from hashlib import sha256
from importlib.metadata import version
from io import BytesIO
import json
from pathlib import Path
import platform
from time import perf_counter_ns
import tracemalloc
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageOps
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from rapidocr_onnxruntime import RapidOCR
import torch

from swarmauri_base.watermarks.provenance import embed_signed, verify_signed
from swarmauri_base.watermarks._dwt_dct import _blocks, _BANDS
from independent import ROOT, CODECS
from scoring import mean, quality, bounds, successes, recovery
from visible import LABEL, MODES, OUT
from swarmauri_evaluator_watermark_composite import WatermarkCompositeEvaluator
from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator
from swarmauri_evaluator_watermark_fidelity import WatermarkFidelityEvaluator
from swarmauri_evaluator_watermark_performance import (
    WatermarkPerformanceEvaluator,
)
from swarmauri_evaluator_watermark_provenance import (
    WatermarkProvenanceEvaluator,
)
from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)
from swarmauri_evaluator_watermark_visibility import (
    WatermarkVisibilityEvaluator,
)
from swarmauri_measurement_acceptancerate import AcceptanceRateMeasurement
from swarmauri_measurement_biterrorrate import BitErrorRateMeasurement
from swarmauri_measurement_bitsperpixel import BitsPerPixelMeasurement
from swarmauri_measurement_crossplatformconsistency import (
    CrossPlatformConsistencyMeasurement,
)
from swarmauri_measurement_deltae import DeltaEMeasurement
from swarmauri_measurement_detectionconfidence import (
    DetectionConfidenceMeasurement,
)
from swarmauri_measurement_embeddinglatency import EmbeddingLatencyMeasurement
from swarmauri_measurement_errorcorrectionrate import (
    ErrorCorrectionRateMeasurement,
)
from swarmauri_measurement_extractionlatency import (
    ExtractionLatencyMeasurement,
)
from swarmauri_values.measurements.ConfusionMatrix import ConfusionMatrix
from swarmauri_measurement_f1 import F1Measurement
from swarmauri_measurement_failurecount import FailureCountMeasurement
from swarmauri_measurement_issuerverificationrate import (
    IssuerVerificationRateMeasurement,
)
from swarmauri_measurement_lpips import LPIPSMeasurement
from swarmauri_measurement_maximumrecoverablepayload import (
    MaximumRecoverablePayloadMeasurement,
)
from swarmauri_measurement_msssim import MSSSIMMeasurement
from swarmauri_measurement_ocrreadability import OCRReadabilityMeasurement
from swarmauri_measurement_opacityconsistency import (
    OpacityConsistencyMeasurement,
)
from swarmauri_measurement_peakmemory import PeakMemoryMeasurement
from swarmauri_measurement_placementaccuracy import (
    PlacementAccuracyMeasurement,
)
from swarmauri_measurement_precision import PrecisionMeasurement
from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_measurement_regionalcoverage import RegionalCoverageMeasurement
from swarmauri_measurement_repeatability import RepeatabilityMeasurement
from swarmauri_measurement_rocauc import ROCAUCMeasurement
from swarmauri_measurement_signatureverificationrate import (
    SignatureVerificationRateMeasurement,
)
from swarmauri_measurement_symbolerrorrate import SymbolErrorRateMeasurement
from swarmauri_measurement_tamperdetectionrate import (
    TamperDetectionRateMeasurement,
)
from swarmauri_measurement_throughput import ThroughputMeasurement
from swarmauri_measurement_tileuniformity import TileUniformityMeasurement
from swarmauri_measurement_watermarkcontrast import (
    WatermarkContrastMeasurement,
)
from swarmauri_measurement_watermarklatency import WatermarkLatencyMeasurement

from conditions import ATTACKS, combined


def digest(image):
    return sha256(image.tobytes()).hexdigest()


def images(count, start=0):
    with ZipFile(ROOT / "val2017.zip") as archive:
        names = sorted(n for n in archive.namelist() if n.endswith(".jpg"))
        if len(names) != 5000 or not 1 <= count <= len(names):
            raise ValueError(
                "Expected COCO validation 2017 and 1..5000 images"
            )
        for name in names[start : start + count]:
            with Image.open(BytesIO(archive.read(name))) as im:
                yield (
                    name,
                    ImageOps.fit(
                        im.convert("RGB"),
                        (320, 320),
                        method=Image.Resampling.LANCZOS,
                    ),
                )


def channel(codec, image):
    """Inspect native aligned votes before thresholding and RS correction."""
    _, spectrum, index, sign = _blocks(image)
    phase = (
        np.stack([spectrum[:, :, i, j] for i, j in _BANDS[: codec._planes]])
        / codec._step
    )
    votes = codec._votes(phase)
    scores = np.array(
        [np.bincount(index.ravel(), weights=(v * sign).ravel()) for v in votes]
    )
    normalized = scores / np.bincount(index.ravel())
    confidence = DetectionConfidenceMeasurement()(normalized.ravel())
    bits = scores.flatten()
    n = 8 * (codec.payload_bytes + 4 + codec.parity_bytes)
    bits[: bits.size - n] += bits[n:]
    frame = np.packbits(bits[:n] > 0).tobytes()
    return confidence, frame, codec._unpack(scores)


def provenance(codec, src, payload, key):
    signed, sidecar = embed_signed(
        codec, src, payload, issuer="benchmark", key=key
    )

    def check(image, issuer="benchmark"):
        return verify_signed(
            codec, image, sidecar, key=key.public_key(), issuer=issuer
        )

    changed = signed.copy()
    r, g, b = changed.getpixel((0, 0))
    changed.putpixel((0, 0), (r ^ 1, g, b))
    return dict(
        valid=check(signed),
        wrong_issuer=check(signed, "other"),
        tampered=check(changed),
    )


def trial(codec, name, src, key, *, include_combined=False):
    full = sha256(name.encode()).digest()
    payload = full[: codec.payload_bytes]
    start = perf_counter_ns()
    marked = codec.embed(src, payload)
    mid = perf_counter_ns()
    found = codec.extract(marked)
    end = perf_counter_ns()
    tracemalloc.start()
    try:
        repeated = codec.embed(src, payload)
        codec.extract(repeated)
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    pair = src, marked
    scores = dict(
        **quality(*pair),
        ms_ssim=MSSSIMMeasurement()(pair),
        lpips=LPIPSMeasurement()(pair),
        delta_e=DeltaEMeasurement()(pair),
        embedding_ms=EmbeddingLatencyMeasurement()((start, mid)),
        extraction_ms=ExtractionLatencyMeasurement()((mid, end)),
        latency_ms=WatermarkLatencyMeasurement()((start, end)),
    )
    capacity = {}
    for length in (1, 6, 12, 16):
        profile = type(codec)(payload_bytes=length)
        data = full[:length]
        capacity[str(length * 8)] = (
            profile.extract(profile.embed(src, data)) == data
        )
    clean = channel(codec, src)[0]
    scores["confidence"] = channel(codec, marked)[0]
    results = {}
    for label, metric in ATTACKS.items():
        altered = metric.transform(marked)
        actual = codec.extract(altered)
        results[label] = None if actual is None else actual.hex()
    if include_combined:
        for label, altered in combined(marked):
            actual = codec.extract(altered)
            results[label] = None if actual is None else actual.hex()
    # Uncorrectable frames receive no correction credit.
    noisy = ATTACKS["noise"].transform(marked, sigma=9)
    _, before, decoded = channel(codec, noisy)
    ref = codec._pack(payload)[: len(before)]
    after = (
        codec._pack(decoded)[: len(before)] if decoded is not None else before
    )
    return dict(
        file=name,
        sha=digest(src),
        marked=digest(marked),
        repeat=digest(repeated),
        payload=payload.hex(),
        found=None if found is None else found.hex(),
        negative=codec.detect(src),
        clean_confidence=clean,
        peak_bytes=peak,
        capacity=capacity,
        scores=scores,
        channel=[x.hex() for x in (ref, before, after)],
        attacks=results,
        **provenance(codec, src, payload, key),
    )


def average(rows):
    return {k: mean(r[k] for r in rows) for k in rows[0]}


def assess(scores, policies):
    results = [p.evaluate(scores) for p in policies]
    results.append(WatermarkCompositeEvaluator().evaluate(results))
    return [asdict(r) for r in results]


def summarize(rows, other=None):
    scores = average([r["scores"] for r in rows])
    labels = [(True, r["found"] is not None) for r in rows] + [
        (False, r["negative"]) for r in rows
    ]
    matrix = ConfusionMatrix(
        true_positive=labels.count((True, True)),
        false_positive=labels.count((False, True)),
        false_negative=labels.count((True, False)),
        true_negative=labels.count((False, False)),
    )
    ranked = [(True, r["scores"]["confidence"]) for r in rows] + [
        (False, r["clean_confidence"]) for r in rows
    ]
    for k, metric in ATTACKS.items():
        scores[k] = metric(
            (
                bytes.fromhex(r["payload"]),
                bytes.fromhex(r["attacks"][k])
                if r["attacks"][k] is not None
                else None,
            )
            for r in rows
        )
    conditions = rows[0]["attacks"]
    for k in conditions:
        if k not in ATTACKS:
            scores[k] = recovery(
                ((r, r["attacks"][k]) for r in rows), "payload"
            )["ratio"]
    reference, before, after = (
        b"".join(bytes.fromhex(r["channel"][i]) for r in rows)
        for i in range(3)
    )
    correct = [r["found"] == r["payload"] for r in rows]
    maximum = MaximumRecoverablePayloadMeasurement()(
        (int(n), success) for r in rows for n, success in r["capacity"].items()
    )
    scores.update(
        recovery=AcceptanceRateMeasurement()(correct),
        failures=FailureCountMeasurement()(correct),
        bit_error_rate=BitErrorRateMeasurement()((reference, before)),
        symbol_error_rate=SymbolErrorRateMeasurement()((reference, before)),
        error_correction_rate=ErrorCorrectionRateMeasurement()(
            (reference, before, after)
        )
        if before != reference
        else None,
        maximum_payload=maximum,
        bits_per_pixel=BitsPerPixelMeasurement()((int(maximum), 320, 320))
        if maximum
        else None,
        precision=PrecisionMeasurement().evaluate(matrix)
        if any(v for _, v in labels)
        else None,
        recall=RecallMeasurement().evaluate(matrix),
        f1=F1Measurement().evaluate(matrix),
        roc_auc=ROCAUCMeasurement()(ranked),
        signature_verification=SignatureVerificationRateMeasurement()(
            r["valid"] for r in rows
        ),
        tamper_detection=TamperDetectionRateMeasurement()(
            r["tampered"] for r in rows
        ),
        issuer_verification=IssuerVerificationRateMeasurement()(
            pair
            for r in rows
            for pair in ((True, r["valid"]), (False, r["wrong_issuer"]))
        ),
        throughput=ThroughputMeasurement().evaluate(
            len(rows), scores["latency_ms"] * len(rows) / 1000
        ),
        peak_bytes=PeakMemoryMeasurement()(r["peak_bytes"] for r in rows),
        repeatability=RepeatabilityMeasurement()(
            (bytes.fromhex(r["marked"]), bytes.fromhex(r["repeat"]))
            for r in rows
        ),
        cross_platform=None,
    )
    if other:
        platform_name, records = other
        if [(r["file"], r["sha"], r["payload"]) for r in rows] != [
            (r["file"], r["sha"], r["payload"]) for r in records
        ]:
            raise ValueError("Mismatched comparison inputs")
        scores["cross_platform"] = CrossPlatformConsistencyMeasurement()(
            (
                platform.system(),
                platform_name,
                bytes.fromhex(a["marked"]),
                bytes.fromhex(b["marked"]),
            )
            for a, b in zip(rows, records)
        )
    policies = [
        WatermarkFidelityEvaluator(),
        WatermarkRobustnessEvaluator(
            thresholds={
                "recovery": 0.95,
                "repeatability": 1,
                "cross_platform": 1,
                **dict.fromkeys(conditions, 0.95),
            }
        ),
        WatermarkDetectionEvaluator(
            thresholds={"precision": 0.99, "recall": 0.99}
        ),
        WatermarkPerformanceEvaluator(thresholds={"latency_ms": 100}),
        WatermarkProvenanceEvaluator(),
    ]
    return dict(
        scores=scores,
        negative=bounds(successes(r["negative"] for r in rows), len(rows)),
        assessments=assess(scores, policies),
        rows=rows,
    )


def visible_trial(codec, src, ocr):
    marked = codec.apply(src, LABEL)
    grid = src, marked, 4, 4
    data = dict(
        contrast=WatermarkContrastMeasurement()((src, marked)),
        regional_coverage=RegionalCoverageMeasurement()(grid),
        tile_uniformity=TileUniformityMeasurement()(grid),
    )
    if codec.mode == "background":
        # The first complete tile is centered in its expanded rotation box.
        tile = codec.apply(Image.new("RGBA", src.size), LABEL).getchannel("A")
        box = tile.crop((0, 0, 120, 100)).getbbox()
        view = marked.crop(box).rotate(
            -codec.angle, expand=True, resample=Image.Resampling.BICUBIC
        )
        mask = tile.crop(box).rotate(-codec.angle, expand=True)
        view = view.crop(mask.getbbox())
    else:
        solo = codec.model_copy(update={"mode": "corner"})
        box = solo.apply(Image.new("RGBA", src.size), LABEL).getbbox()
        view = marked.crop(box)
    view = view.resize(
        (view.width * 4, view.height * 4), Image.Resampling.LANCZOS
    )
    result, _ = ocr(
        np.asarray(view)[:, :, ::-1].copy(),
        use_det=False,
        use_cls=False,
        use_rec=True,
    )
    text = result[0][0] if result else ""
    data["readability"] = OCRReadabilityMeasurement()((LABEL, text))
    return data, text


def probe(codec):
    # Square opaque logo makes expected geometry independent of font metrics.
    data = {}
    for layer in ("corner", "background"):
        if codec.mode not in ("both", layer):
            continue
        single = codec.model_copy(update={"mode": layer})
        mask = single.apply(
            Image.new("RGBA", (320, 320)), Image.new("RGBA", (64, 64), "white")
        ).getchannel("A")
        alpha = getattr(codec, layer + "_opacity")
        data[layer] = OpacityConsistencyMeasurement()(
            [(alpha, mask.getextrema()[1] / 255)]
        )
        if layer == "corner":
            x = 13 if codec.corner.endswith("left") else 227
            y = 13 if codec.corner.startswith("top") else 227
            data["placement"] = PlacementAccuracyMeasurement()(
                ((x, y, x + 80, y + 80), mask.getbbox())
            )
    return data


def visible_rows(codec, inputs, ocr):
    rows = []
    for name, src in inputs:
        scores, text = visible_trial(codec, src, ocr)
        rows.append(dict(file=name, scores=scores, transcript=text))
    return rows


def visibility(codec, inputs, ocr):
    return summarize_visible(codec, visible_rows(codec, inputs, ocr))


def summarize_visible(codec, rows):
    scores = average([r["scores"] for r in rows])
    calibration = probe(codec)
    scores["opacity_consistency"] = mean(
        v for k, v in calibration.items() if k != "placement"
    )
    thresholds = {"opacity_consistency": 0.99, "readability": 0.9}
    if "placement" in calibration:
        scores["placement"] = calibration["placement"]
        thresholds["placement"] = 0.99
    if codec.mode != "corner":
        thresholds["regional_coverage"] = 0.9
    return dict(
        scores=scores,
        calibration=calibration,
        rows=rows,
        assessments=assess(
            scores, [WatermarkVisibilityEvaluator(thresholds=thresholds)]
        ),
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=16)
    parser.add_argument("--other", type=Path)
    parser.add_argument("--output", type=Path, default=OUT / "extended.json")
    args = parser.parse_args()
    torch.set_num_threads(1)
    inputs = list(images(args.count))
    other = json.loads(args.other.read_text()) if args.other else None
    results = dict(
        platform=platform.system(),
        python=platform.python_version(),
        images=len(inputs),
        versions={
            p: version(p)
            for p in (
                "torch",
                "torchvision",
                "lpips",
                "pytorch-msssim",
                "rapidocr-onnxruntime",
                "pillow",
                "numpy",
                "scikit-image",
            )
        },
        visible={},
    )
    key = Ed25519PrivateKey.generate()
    for codec in CODECS:
        rows = [trial(codec, name, src, key) for name, src in inputs]
        prior = (
            (other["platform"], other[codec.type]["rows"]) if other else None
        )
        results[codec.type] = summarize(rows, prior)
        print(codec.type, results[codec.type]["scores"])
    ocr = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1)
    for name, codec in MODES.items():
        results["visible"][name] = visibility(codec, inputs, ocr)
        print(name, results["visible"][name]["scores"])
    args.output.write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf8"
    )


if __name__ == "__main__":
    main()
