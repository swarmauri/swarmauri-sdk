"""Run the explicitly offline reference composition."""

import argparse
import asyncio
import tempfile
import json

from swarmauri_permission_default import Permission
from .DocumentAssistantWorkflow import DocumentAssistantWorkflow
from swarmauri_workflowfixtures_local import run_document_workflow


async def run(directory):
    return await run_document_workflow(
        DocumentAssistantWorkflow,
        directory,
        Permission("documents:read", "document:123", "demo"),
        "Revenue increased by 12%.",
        "demo:alice",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Offline fixture model with real JWT/grant verification"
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
