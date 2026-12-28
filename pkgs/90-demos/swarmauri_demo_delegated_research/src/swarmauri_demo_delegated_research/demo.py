"""Run offline research with real keys, grants and agent execution."""

import argparse
import asyncio
import json
import tempfile

from swarmauri_base.permissions import Permission
from swarmauri_keyprovider_local import LocalKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.crypto.enums import KeyUse, ExportPolicy
from swarmauri_tokens_jwt import JWTTokenService
from swarmauri_workflow_delegatedresearch.DelegatedResearchWorkflow import (
    DelegatedResearchWorkflow,
)


def document_model(resource):
    """Request one read, then report the tool response without inference."""

    def reply(messages, tools):
        for message in reversed(messages):
            if message.get("role") == "tool":
                return {
                    "role": "assistant",
                    "content": "Document result: " + message["content"],
                }
        call = {
            "name": "ReadDocument",
            "arguments": json.dumps({"resource": resource}),
        }
        return {
            "role": "assistant",
            "content": None,
            "tool_calls": [
                {"id": "read-document", "type": "function", "function": call}
            ],
        }

    return reply


async def run(directory, text):
    keys = LocalKeyProvider()
    ref = await keys.create_key(
        KeySpec(
            klass=KeyClass.asymmetric,
            alg=KeyAlg.RSA_PSS_SHA256,
            uses=(KeyUse.SIGN, KeyUse.VERIFY),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            size_bits=2048,
        )
    )
    issuer = "https://reference.local"
    tokens = JWTTokenService(keys, default_issuer=issuer)
    kid = ref.kid
    actor = "demo:alice"
    permission = Permission("documents:read", "document:123", "demo")
    workflow = DelegatedResearchWorkflow.create(
        directory,
        tokens=tokens,
        kid=kid,
        issuer=issuer,
        model_factory=document_model,
        authorize=lambda subject, requested: subject == actor,
        documents={permission.target: text},
        permission=permission,
    )
    result = await workflow.run(actor)
    return result, workflow.runtime.events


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
