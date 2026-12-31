"""Rerun the matched CIFAR and COCO controls after the CRC change."""

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest.mock import patch

from false_positives import DATA, OUT, fingerprint, job
from false_positive_report import coco, controls, verify_bounds
import independent_report
from swarmauri_watermark_hybrid import HybridWatermark


def run(folder, matched_coco=False):
    folder.mkdir(exist_ok=False, parents=True)
    if matched_coco:
        with ProcessPoolExecutor(14) as pool:
            tasks = [pool.submit(job, folder, "coco", i) for i in range(100)]
            for task in tasks:
                task.result()
        result = coco(folder, folder)
        for rate in result["rates"].values():
            verify_bounds(rate)
        (folder / "summary.json").write_text(json.dumps(result, indent=2))
        return
    # The original benchmark uses read-only memory maps.
    target = folder / "cifar.bin"
    if not target.exists():
        import shutil

        shutil.copyfile(DATA / "cifar.bin", target)
    with ProcessPoolExecutor(8) as pool:
        futures = [pool.submit(job, folder, "cifar", i) for i in range(60)]
        for f in futures:
            f.result()
    result = controls(folder, folder, "cifar", 60, 1000)
    for value in result["rates"].values():
        verify_bounds(value)
    prior = json.loads(
        (OUT / "updated-controls" / "summary.json").read_text()
    )["cifar"]["hits"]
    migration = HybridWatermark(legacy_crc16=True)
    with (
        patch.object(
            independent_report,
            "CODECS",
            (migration, independent_report.CODECS[1]),
        ),
        patch.object(independent_report, "ROOT", folder),
    ):
        for hit in prior:
            row = [hit["row"], hit["sha256"], hit["provider"], hit["payload"]]
            replay = independent_report.replay("cifar", hit["shard"], row)
            if replay != hit:
                raise ValueError("Legacy behavior changed")
    result["sources"] = fingerprint()
    result["legacy_hits_reproduced"] = len(prior)
    (folder / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--coco", action="store_true")
    args = parser.parse_args()
    run(args.folder, args.coco)
