"""Read a JSON request and reserve stdout for results."""

import argparse
import json
from pathlib import Path
import sys
from .service import OPERATIONS, invoke


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=sorted(OPERATIONS))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--schema", action="store_true")
    options = parser.parse_args()
    if options.schema:
        print(
            json.dumps(
                OPERATIONS[options.operation]
                .__annotations__["request"]
                .model_json_schema()
            )
        )
        return
    try:
        raw = sys.stdin.buffer.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("Request too large")
        print(
            json.dumps(
                invoke(options.root, options.operation, json.loads(raw)),
                allow_nan=False,
            )
        )
    except Exception as error:
        parser.exit(
            1,
            f"Review failed ({type(error).__name__}). Check inputs.\n",
        )


if __name__ == "__main__":
    main()
