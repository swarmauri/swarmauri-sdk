"""Independently replay a fixed sample using the installed final decoders."""

import gzip
import json
from time import perf_counter_ns
from conditions import ATTACKS, combined
from extended import OUT, images, CODECS, digest, WatermarkLatencyMeasurement
from scoring import percentile


def main():
    data = json.loads(
        gzip.decompress((OUT / "full-trials.json.gz").read_bytes())
    )
    results = {}
    for codec in CODECS:
        timings = {}
        for index, (name, src) in enumerate(images(25)):
            row = data["paired"][codec.type][index]
            assert name == row["file"] and digest(src) == row["sha"]
            mark = codec.embed(src, bytes.fromhex(row["payload"]))
            assert digest(mark) == row["marked"]
            views = {k: v.transform(mark) for k, v in ATTACKS.items()}
            views.update(combined(mark))
            views["clean"] = src
            for k, view in views.items():
                start = perf_counter_ns()
                found = codec.extract(view)
                end = perf_counter_ns()
                timings.setdefault(k, []).append(
                    WatermarkLatencyMeasurement()((start, end))
                )
                if k == "clean":
                    assert bool(found) == row["negative"]
                else:
                    assert (found.hex() if found is not None else None) == row[
                        "attacks"
                    ][k]
        results[codec.type] = {
            k: dict(p50=percentile(v, 50), p95=percentile(v, 95))
            for k, v in timings.items()
        }
    (OUT / "full-latency-ms.json").write_text(
        json.dumps(results, indent=2) + "\n"
    )
    for name, row in results.items():
        print(
            name,
            {
                k: round(row[k]["p50"], 2)
                for k in (
                    "original",
                    "clean",
                    "screenshot",
                    "rotation",
                    "blur",
                    "perspective",
                    "rotation_screenshot_jpeg85",
                )
            },
        )


if __name__ == "__main__":
    main()
