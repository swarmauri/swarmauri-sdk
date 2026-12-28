"""Command line interface for offline development benchmarks."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


class ReviewBenchPlugin:
    def replay(self):
        from swarmauri_benchmark_pythonbindings.replay import replay

        return replay()

    def simulate(self, task, ledger):
        return self._worker(task, ["--simulate", str(ledger)])

    def _worker(self, task, args):
        from swarmauri_benchmark_repositorydevelopment import isolated_runner

        if (
            not isinstance(task, dict)
            or not isinstance(task.get("roles"), list)
            or len(task["roles"]) > 3
        ):
            raise ValueError(
                "Provide at most three roles including orchestration"
            )
        proc = subprocess.run(
            [sys.executable, "-I", "-S", isolated_runner.__file__, *args],
            input=json.dumps(task).encode(),
            capture_output=True,
        )
        if proc.returncode:
            raise ValueError(
                proc.stderr.decode(errors="replace").splitlines()[-1]
                if proc.stderr
                else "Worker failed"
            )
        return json.loads(proc.stdout)


def main():
    parser = argparse.ArgumentParser()
    cmds = parser.add_subparsers(dest="command", required=True)
    cmds.add_parser("replay")
    for op in ["simulate", "run", "report", "compare"]:
        command = cmds.add_parser(op)
        command.add_argument("source", type=Path)
        if op == "simulate":
            command.add_argument("--ledger", required=True, type=Path)
        if op == "run":
            command.add_argument("--runtime", required=True, type=Path)
            command.add_argument("--checkpoint", required=True, type=Path)
        if op in {"compare", "report"}:
            command.add_argument("--tasks", type=int, default=24)
            command.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()
    plugin = ReviewBenchPlugin()
    if args.command == "replay":
        result = plugin.replay()
    else:
        data = json.loads(args.source.read_text(encoding="utf-8-sig"))
        if args.command == "simulate":
            result = plugin.simulate(data, args.ledger)
        elif args.command == "run":
            result = plugin._worker(
                data,
                [
                    "--local",
                    str(args.runtime.resolve()),
                    str(args.checkpoint.resolve()),
                ],
            )
        else:
            from swarmauri_benchmark_repositorydevelopment.score import (
                paired,
                detection,
            )

            result = {
                "timing": paired(
                    data["sessions"], tasks=args.tasks, repeats=args.repeats
                )
            }
            if args.command == "report":
                result["findings"] = detection(data["cases"])
    print(json.dumps(result, indent=2))
