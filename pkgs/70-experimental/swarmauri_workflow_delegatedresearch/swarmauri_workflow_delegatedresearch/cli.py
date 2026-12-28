"""Run offline research with real keys, grants and agent execution."""

import argparse
import asyncio
import json
import tempfile

from swarmauri_permission_default import Permission
from swarmauri_workflowfixtures_local import run_document_workflow
from .DelegatedResearchWorkflow import DelegatedResearchWorkflow


async def run(directory):
    return await run_document_workflow(
        DelegatedResearchWorkflow,
        directory,
        Permission("documents:read", "document:123", "demo"),
        "Revenue increased by 12%.",
        "demo:alice",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Offline fixture models with real delegation enforcement"
    )
    parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        result, trace = asyncio.run(run(directory))
    print(
        json.dumps(
            {"execution": result.to_payload(), "trace": trace}, indent=2
        )
    )
    if result.status != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
