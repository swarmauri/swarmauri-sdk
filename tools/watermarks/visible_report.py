"""Build the visible watermark report from the complete measured output."""

import gzip
import json
from pathlib import Path
from scoring import mean
from math import isclose

HERE = Path(__file__).resolve().parent
OUT = HERE / "evidence"


def report():
    raw = json.loads((OUT / "visible.json").read_text())
    rows = json.loads(
        gzip.decompress((OUT / "visible-trials.json.gz").read_bytes())
    )
    assert len({row["file"] for row in rows}) == len(rows) == 5000
    assert len(raw["modes"]) == 9
    lines = []
    for name, stats in raw["modes"].items():
        for field, summary in stats.items():
            assert isclose(
                summary["mean"], mean(row[name][field] for row in rows)
            )

        def avg(field):
            return stats[field]["mean"]

        label = name.replace("_", " ").title()
        lines.append(
            f"| {label} | {avg('coverage'):.2%} | "
            f"{avg('strong_coverage'):.2%} | {avg('mean_delta'):.1f} | "
            f"{avg('psnr'):.2f} | {avg('ssim'):.4f} | "
            f"{stats['render_ms']['p50']:.2f} | "
            f"{avg('crop_retained'):.1%} | "
            f"{avg('half_jpeg85_strong'):.2%} |"
        )
    path = HERE / "VISIBLE.md"
    body = path.read_text(encoding="utf8")
    first = body.index("|---")
    start = body.index("\n", first) + 1
    end = body.index("\n\n", start)
    body = body[:start] + "\n".join(lines) + body[end:]
    path.write_text(body, encoding="utf8")


if __name__ == "__main__":
    report()
