"""Render the numerical tables from the validated full benchmark summary."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ("HybridWatermark", "NeuralWatermark")
LABELS = {
    "original": "Original",
    "screenshot": "Simulated screen resize, 80%",
    "browser_screenshot": "Chrome screenshot, 80%",
    "rotation": "Rotation 5°",
    "perspective": "Horizontal perspective 0.04",
    "blur": "Gaussian blur, radius 1",
    "noise": "Gaussian noise, σ = 4",
    "jpeg70": "JPEG 70",
    "half": "Half scale",
    "crop75": "Offset crop to 75% width",
    "half_jpeg85": "Half scale → JPEG 85",
    "crop75_jpeg70": "Crop → JPEG 70",
    "rotate90_jpeg85": "Rotation 90° → JPEG 85",
    "rotate90_half_jpeg85": "Rotation 90° → half scale → JPEG 85",
    "crop75_resize75_jpeg85": "Crop → 75% scale → JPEG 85",
    "rotate5_jpeg85": "Rotation 5° → JPEG 85",
    "blur_jpeg85": "Blur → JPEG 85",
    "perspective_jpeg85": "Perspective → JPEG 85",
    "screenshot_jpeg85": "Screen resize → JPEG 85",
    "rotation_screenshot_jpeg85": "Rotation 5° → screen resize → JPEG 85",
    "blur_screenshot_jpeg85": "Blur → screen resize → JPEG 85",
}


def tables(result):
    rows = [result[k] for k in NAMES]
    n = result["images"]
    yield "## Exact payload recovery"
    yield ""
    yield "| Condition | Hybrid | Neural |"
    yield "|---|---:|---:|"
    for k, label in LABELS.items():
        cells = []
        for data in rows:
            c = data["counts"][k]
            assert c["correct"] + c["wrong"] + c["miss"] == n
            assert data["scores"][k] == c["ratio"]
            cells.append(f"{c['correct']:,} ({c['ratio']:.2%})")
        yield f"| {label} | " + " | ".join(cells) + " |"
    yield ""
    for name, data in zip(NAMES, rows):
        wrong = sum(c["wrong"] for c in data["counts"].values())
        misses = sum(c["miss"] for c in data["counts"].values())
        yield f"- {name} had {misses:,} missing and {wrong:,} incorrect IDs."
    for population, key in [(5000, "paired_5000"), (16, "paired_16")]:
        yield ""
        yield f"## Paired comparison on {population:,} images"
        yield ""
        yield (
            "Cells show exact recoveries before → after, with gains "
            "and losses on individual images."
        )
        yield ""
        yield "| Condition | Hybrid | Neural |"
        yield "|---|---:|---:|"
        for k in rows[0][key]:
            cells = []
            for data in rows:
                c = data[key][k]
                assert sum(c.values()) == population
                same, gain, loss = c["both"], c["gained"], c["lost"]
                cells.append(
                    f"{same + loss:,} → {same + gain:,} (+{gain:,}, −{loss:,})"
                )
            yield f"| {LABELS[k]} | " + " | ".join(cells) + " |"
    yield ""
    yield "## Image quality, capacity and cost"
    yield ""
    yield "| Metric | Hybrid | Neural |"
    yield "|---|---:|---:|"
    for key, label, fmt in [
        ("psnr", "PSNR in dB", ".2f"),
        ("ssim", "SSIM", ".5f"),
        ("ms_ssim", "MS-SSIM", ".5f"),
        ("lpips", "SqueezeNet LPIPS", ".5f"),
        ("delta_e", "CIEDE2000", ".4f"),
        ("confidence", "Mean absolute normalized votes", ".5f"),
        ("bit_error_rate", "Raw bit errors at σ = 9", ".4%"),
        ("symbol_error_rate", "Raw byte errors at σ = 9", ".4%"),
        ("error_correction_rate", "Damaged bytes corrected", ".2%"),
        ("maximum_payload", "Largest payload always recovered, bits", ".0f"),
        ("bits_per_pixel", "Net capacity, bits per pixel", ".6f"),
        ("precision", "Precision", ".5f"),
        ("recall", "Recall", ".5f"),
        ("f1", "F1", ".5f"),
        ("roc_auc", "ROC AUC", ".6f"),
        ("signature_verification", "Signature verification", ".2%"),
        ("issuer_verification", "Issuer verification", ".2%"),
        ("tamper_detection", "Tamper detection", ".2%"),
        ("repeatability", "Repeat embedding agreement", ".2%"),
        ("embedding_ms", "Mean embedding, ms", ".3f"),
        ("extraction_ms", "Mean native extraction, ms", ".3f"),
        ("latency_ms", "Mean native round trip, ms", ".3f"),
        ("throughput", "Native round trips per active second", ".1f"),
        ("peak_bytes", "Peak traced bytes", ",.0f"),
    ]:
        cells = [
            format(d["scores"][key], fmt)
            if d["scores"][key] is not None
            else "Unknown"
            for d in rows
        ]
        yield f"| {label} | " + " | ".join(cells) + " |"
    yield (
        "| Native round trip p95, ms | "
        + " | ".join(f"{d['p95']['latency_ms']:.3f}" for d in rows)
        + " |"
    )
    yield ""
    for name, data in zip(NAMES, rows):
        stats = data["negative"]
        yield (
            f"- {name} detected {stats['positive']} IDs on "
            f"{stats['n']:,} clean images. The upper limit is "
            f"{stats['upper_ppm']:.2f} per million."
        )
    yield ""
    yield "## Visible watermark rerun"
    yield ""
    yield "| Mode | OCR similarity | Contrast | Coverage | Uniformity |"
    yield "|---|---:|---:|---:|---:|"
    for k, data in result["visible"].items():
        s = data["scores"]
        yield (
            f"| {k.replace('_', ' ')} | {s['readability']:.2%} | "
            f"{s['contrast']:.4f} | {s['regional_coverage']:.2%} | "
            f"{s['tile_uniformity']:.3f} |"
        )


def render():
    result = json.loads((HERE / "evidence" / "full.json").read_text())
    path = HERE / "FULL.md"
    text = path.read_text(encoding="utf8")
    start = text.index("<!-- results -->") + len("<!-- results -->")
    end = text.index("<!-- end results -->")
    path.write_text(
        text[:start]
        + "\n\n"
        + "\n".join(tables(result))
        + "\n\n"
        + text[end:],
        encoding="utf8",
    )


if __name__ == "__main__":
    render()
