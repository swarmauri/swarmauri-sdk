"""Run offline research with real keys, grants and agent execution."""

import argparse
import asyncio
import json
import tempfile

from swarmauri_permission_default import Permission
from swarmauri_workflowfixtures_local import run_document_workflow
from swarmauri_workflow_delegatedresearch.DelegatedResearchWorkflow import (
    DelegatedResearchWorkflow,
)


async def run(directory, text):
    return await run_document_workflow(
        DelegatedResearchWorkflow,
        directory,
        Permission("documents:read", "document:123", "demo"),
        text,
        "demo:alice",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Offline fixture models with real delegation enforcement"
    )
    parser.add_argument(
        "--text",
        default="Revenue increased by 12%.",
        help="Synthetic document contents to include in the trace.",
    )
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        result, trace = asyncio.run(run(directory, args.text))
    print(
        json.dumps(
            {"execution": result.to_payload(), "trace": trace}, indent=2
        )
    )
    if result.status != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
