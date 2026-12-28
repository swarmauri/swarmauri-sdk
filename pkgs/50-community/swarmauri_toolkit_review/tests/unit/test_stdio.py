"""Check the actual stdio transport in a fresh working directory."""

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import pytest


@pytest.mark.unit
def test_stdio(tmp_path):
    async def probe():
        params = StdioServerParameters(
            command=sys.executable,
            args=["-m", "swarmauri_toolkit_review.mcp_server"],
            cwd=tmp_path,
        )
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as client:
                await client.initialize()
                assert len((await client.list_tools()).tools) == 10

                def snapshot(revision, present):
                    return {
                        "context": {
                            "subject": {
                                "kind": "api",
                                "id": "demo",
                                "revision": revision,
                            },
                            "policy": "api-v1",
                            "scope": "query",
                            "run_id": revision,
                        },
                        "criteria": [
                            {
                                "dimension": "missingness",
                                "expectation": {
                                    "id": "query",
                                    "expected": "present",
                                    "source": "spec",
                                },
                                "evidence": {
                                    "location": "api.log",
                                    "revision": revision,
                                    "method": "probe",
                                    "level": "verified",
                                },
                                "values": [present],
                            }
                        ],
                    }

                response = await client.call_tool(
                    "evaluate_quality",
                    {
                        "request": {
                            "snapshots": [
                                snapshot("a", True),
                                snapshot("b", False),
                            ]
                        }
                    },
                )
                assert not response.isError, response.content
                report = response.structuredContent
                assert report["target"]["verdict"] == "blocked"
                assert report["references"][0]["subject"] == ["demo", "a"]
                assert report["convergence"]["route"] == "reconcile"
                assert [p["deficiency"] for p in report["population"]] == [
                    0,
                    1,
                ]
                change = report["comparisons"][0]["changes"]
                assert change["regressed"] == ["missingness:query"]

                async def check_scripts():
                    response = await client.call_tool(
                        "review_repository", {"request": {"scripts": ["test"]}}
                    )
                    assert not response.isError
                    return response.structuredContent["status"]

                assert await check_scripts() == "blocked"
                (tmp_path / "package.json").write_text(
                    '{"scripts":{"test":"never-execute-this"}}'
                )
                assert await check_scripts() == "checked"
                result = await client.call_tool(
                    "review_work", {"request": {"requirements": ["proof"]}}
                )

                async def discover():
                    response = await client.call_tool(
                        "review_scope", {"request": {"discover": "."}}
                    )
                    assert not response.isError
                    return response.structuredContent

                assert (await discover())["unparsed_count"] == 0
                source = tmp_path / "changed.py"
                source.write_text("def")
                assert (await discover())["unparsed"] == ["changed.py"]
                source.write_text("pass")
                assert (await discover())["unparsed_count"] == 0
                assert not result.isError
                assert result.structuredContent["verdict"] == "indeterminate"

    asyncio.run(asyncio.wait_for(probe(), timeout=40))
