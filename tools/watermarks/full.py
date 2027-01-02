"""Resumable COCO extension. Use a fresh cache when changing inputs."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import gzip
import hashlib
import json
from importlib.metadata import version
import platform
from scoring import recovery, percentile
from pathlib import Path

from extended import (
    torch,
    RapidOCR,
    CODECS,
    MODES,
    ROOT,
    OUT,
    Ed25519PrivateKey,
    images,
    visible_rows,
    summarize_visible,
    trial,
    summarize,
    digest,
)
from independent import fingerprint

BATCH = 25
TOTAL = 5000


@lru_cache
def reader():
    return RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1)


def sources(mode):
    files = [Path(__file__), Path(__file__).with_name("extended.py")]
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files} | fingerprint(visible=mode == "visible")


def work(job):
    mode, start, path = job
    if path.exists():
        return
    torch.set_num_threads(1)
    inputs = list(images(BATCH, start))
    if mode == "visible":
        data = {k: visible_rows(v, inputs, reader()) for k, v in MODES.items()}
    else:
        key = Ed25519PrivateKey.generate()
        data = {
            c.type: [
                trial(c, name, src, key, include_combined=True)
                for name, src in inputs
            ]
            for c in CODECS
        }
    tmp = path.with_suffix(".tmp")
    tmp.write_text(
        json.dumps(
            dict(
                start=start,
                data=data,
                providers={
                    k: v
                    for k, v in sources(mode).items()
                    if k not in ("extended.py", "full.py")
                },
                sha=[digest(src) for _, src in inputs],
            ),
            allow_nan=False,
        )
    )
    tmp.replace(path)


def run(mode, cache, workers):
    folder = cache / mode
    folder.mkdir(exist_ok=True, parents=True)
    jobs = [(mode, i, folder / f"{i:04}.json") for i in range(0, TOTAL, BATCH)]
    with ProcessPoolExecutor(workers) as pool:
        for i, _ in enumerate(pool.map(work, jobs), 1):
            if i % 10 == 0:
                print(mode, i * BATCH, flush=True)


CONDITIONS = (
    "original",
    "screenshot",
    "browser_screenshot",
    "rotation",
    "perspective",
    "blur",
    "noise",
    "jpeg70",
    "half",
    "crop75",
    "half_jpeg85",
    "crop75_jpeg70",
    "rotate90_jpeg85",
    "rotate90_half_jpeg85",
    "crop75_resize75_jpeg85",
    "rotate5_jpeg85",
    "blur_jpeg85",
    "perspective_jpeg85",
    "screenshot_jpeg85",
    "rotation_screenshot_jpeg85",
    "blur_screenshot_jpeg85",
)


def assembled(cache, *, refined=False):
    baseline = json.loads(
        gzip.decompress((OUT / "coco-trials.json.gz").read_bytes())
    )
    if len(baseline) != TOTAL or len({r["sha"] for r in baseline}) != TOTAL:
        raise ValueError("Incomplete independent evidence")
    providers = {
        k: v
        for k, v in sources("invisible").items()
        if k not in ("full.py", "extended.py")
    }
    visible_sources = fingerprint(visible=True)
    metadata = set()
    paired = {c.type: [] for c in CODECS}
    visible = {k: [] for k in MODES}
    for start in range(0, TOTAL, BATCH):
        prior = baseline[start : start + BATCH]

        def read(mode):
            folder = mode
            if refined:
                folder = {
                    "invisible": "refined",
                    "browser": "browser-refined",
                }.get(mode, mode)
            record = json.loads(
                (cache / folder / f"{start:04}.json").read_text()
            )
            if record["start"] != start:
                raise ValueError("Wrong start index")
            if mode != "browser" and record["sha"] != [
                r["sha"] for r in prior
            ]:
                raise ValueError("Input pixels changed")
            for rows in record["data"].values():
                if [r["file"] for r in rows] != [r["file"] for r in prior]:
                    raise ValueError("Source order mismatch")
            return record

        blind = read("invisible")
        if blind["providers"] != providers:
            raise ValueError("Provider source changed during run")
        browser = read("browser")
        metadata.add(
            (browser["channel"], browser["browser"], browser["playwright"])
        )
        overlays = read("visible")
        if overlays["providers"] != visible_sources:
            raise ValueError("Visible provider changed")
        for k, rows in visible.items():
            rows.extend(overlays["data"][k])
        for k, rows in paired.items():
            for before, row, capture in zip(
                prior, blind["data"][k], browser["data"][k], strict=True
            ):
                if (
                    row["payload"] != before["id"]
                    or row["sha"] != before["sha"]
                    or row["marked"] != capture["marked"]
                ):
                    raise ValueError("Browser or provider input mismatch")
                row["attacks"]["browser_screenshot"] = capture["found"]
                row["capture"] = capture["capture"]
                if capture.get("retried"):
                    row.setdefault("retried", []).append("browser_screenshot")
                if (
                    set(row["attacks"]) != set(CONDITIONS)
                    or row["attacks"]["original"] != row["found"]
                ):
                    raise ValueError("Incomplete or inconsistent observations")
                rows.append(row)
    if len(metadata) != 1:
        raise ValueError("Browser versions differ")
    channel, browser, playwright = metadata.pop()
    return (
        paired,
        visible,
        baseline,
        dict(channel=channel, browser=browser, playwright=playwright),
    )


def score(paired, visible, baseline, metadata):
    previous = json.loads((OUT / "extended.json").read_text())
    results = dict(
        platform=platform.system(),
        python=platform.python_version(),
        images=TOTAL,
        trials=len(CONDITIONS) * len(paired) * TOTAL,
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
                "reedsolo",
                "scipy",
            )
        },
        browser=metadata,
        sources=sources("invisible") | sources("visible"),
        visible={},
    )
    for k, rows in paired.items():
        data = summarize(rows)
        del data["rows"]
        data["counts"] = {
            name: recovery(((r, r["attacks"][name]) for r in rows), "payload")
            for name in CONDITIONS
        }
        data["p95"] = {
            field: percentile([r["scores"][field] for r in rows], 95)
            for field in ("embedding_ms", "extraction_ms", "latency_ms")
        }
        old = previous[k]["rows"]
        aligned = rows[: len(old)]
        if [(r["file"], r["marked"]) for r in old] != [
            (r["file"], r["marked"]) for r in aligned
        ]:
            raise ValueError("Original extension pixel mismatch")
        data["paired_16"] = {
            name: changes(old, aligned, lambda r: r["attacks"][name], name)
            for name in old[0]["attacks"]
        }
        data["paired_5000"] = {
            name: changes(baseline, rows, lambda r: r[k][name], name)
            for name in CONDITIONS
            if name in baseline[0][k]
        }
        results[k] = data
    for name, rows in visible.items():
        data = summarize_visible(MODES[name], rows)
        del data["rows"]
        results["visible"][name] = data
    return results


def changes(before, after, get_old, key):
    counts = {"both": 0, "gained": 0, "lost": 0, "neither": 0}
    for a, b in zip(before, after, strict=True):
        old = get_old(a) == b["payload"]
        new = b["attacks"][key] == b["payload"]
        counts[("neither", "gained", "lost", "both")[2 * old + new]] += 1
    return counts


def report(cache, *, refined=False):
    paired, visible, baseline, metadata = assembled(cache, refined=refined)
    results = score(paired, visible, baseline, metadata)
    raw = json.dumps(
        dict(paired=paired, visible=visible),
        separators=(",", ":"),
        allow_nan=False,
    ).encode()
    compressed = gzip.compress(raw, compresslevel=6, mtime=0)
    results["sources"]["browser_capture.py"] = hashlib.sha256(
        Path(__file__).with_name("browser_capture.py").read_bytes()
    ).hexdigest()
    for module in (
        "conditions.py",
        "independent.py",
        "scoring.py",
        "visible.py",
    ):
        results["sources"][module] = hashlib.sha256(
            Path(__file__).with_name(module).read_bytes()
        ).hexdigest()
    if refined:
        results["sources"]["refine.py"] = hashlib.sha256(
            Path(__file__).with_name("refine.py").read_bytes()
        ).hexdigest()
        results["refinement"] = {
            k: sum(len(r["retried"]) for r in v) for k, v in paired.items()
        }
    results["trials_sha256"] = hashlib.sha256(compressed).hexdigest()
    (OUT / "full-trials.json.gz").write_bytes(compressed)
    (OUT / "full.json").write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n"
    )
    for k in paired:
        print(k, results[k]["scores"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["visible", "invisible", "report"])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cache", type=Path, default=ROOT / "extended-full")
    parser.add_argument("--refined", action="store_true")
    args = parser.parse_args()
    if args.mode == "report":
        report(args.cache, refined=args.refined)
    else:
        run(args.mode, args.cache, args.workers)
