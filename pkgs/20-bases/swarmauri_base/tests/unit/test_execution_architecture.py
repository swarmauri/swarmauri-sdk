"""Keep execution and workflow bases independent of concrete packages."""

import ast
from pathlib import Path

import pytest


@pytest.mark.unit
def test_no_concrete_execution_imports():
    root = Path(__file__).parents[2] / "swarmauri_base"
    forbidden = (
        "swarmauri_decisionrecords_default",
        "swarmauri_executionrecords_default",
        "swarmauri_intent_default",
        "swarmauri_invocationrecords_default",
        "swarmauri_runcheckpoint_default",
        "swarmauri_workflowrecords_default",
        "swarmauri_guardrailrecords_default",
        "swarmauri_billingrecords_default",
        "swarmauri_cryptorecords_default",
        "swarmauri_keyspec_default",
        "swarmauri_signingrecords_default",
        "swarmauri_transportcapabilities_default",
        "swarmauri_compactionplan_default",
        "swarmauri_georecords_default",
        "swarmauri_imageartifact_default",
        "swarmauri_storedimage_default",
        "swarmauri_processrecords_default",
        "swarmauri_toolstep_default",
        "swarmauri_tooldefinition_default",
        "swarmauri_mrerecords_default",
        "swarmauri_poprecords_default",
    )
    for family in (
        "decisions",
        "executions",
        "intents",
        "invocations",
        "run_stores",
        "workflows",
        "guards",
        "guardrails",
        "conversations",
        "geo_stores",
        "image_gens",
        "image_stores",
        "processes",
        "tool_llms",
        "crypto",
        "key_providers",
        "signing",
        "transports",
        "tools",
        "mre_crypto",
        "pop",
        "agents",
        "billing",
    ):
        for path in (root / family).glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text("utf-8"))):
                if isinstance(node, ast.Import):
                    imports = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    imports = [node.module or ""]
                else:
                    continue
                for name in imports:
                    assert name.split(".")[0] not in forbidden, path
