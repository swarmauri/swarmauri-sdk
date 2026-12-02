import asyncio
import json
from io import BytesIO

import httpx
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from MediaSigner import MediaSigner
from PIL import Image
from swarmauri_agent_image_skill import ImageSkillAgent
from swarmauri_agent_image_tool import ImageToolAgent
from swarmauri_core.image_gens.IGenImage import IGenImage
from swarmauri_core.key_providers.types import (
    ExportPolicy,
    KeyAlg,
    KeyClass,
    KeySpec,
    KeyUse,
)
from swarmauri_core.tool_llms import IToolStepModel, ProposedToolCall, ToolStep
from swarmauri_keyprovider_inmemory import InMemoryKeyProvider
from swarmauri_storage_file import FileStorageAdapter
from swarmauri_storage_memory import MemoryStorageAdapter
from swarmauri_tool_generateimage import GenerateImageTool
from swarmauri_tool_signimage import (
    ImageSigningConfig,
    SignImageTool,
    verify_image_signature,
)
from swarmauri_toolkit_image import ImageToolkit


class ImageModel(IGenImage):
    calls = 0

    def generate_image(self, prompt):
        self.calls += 1
        buffer = BytesIO()
        Image.new("RGB", (16, 16), "blue").save(buffer, "PNG")
        return [buffer.getvalue(), buffer.getvalue()]

    async def agenerate_image(self, prompt):
        raise NotImplementedError

    def batch_generate(self, prompts):
        raise NotImplementedError

    async def abatch_generate(self, prompts):
        raise NotImplementedError


class ScriptedModel(IToolStepModel):
    tool_step_protocol = "test"

    def __init__(self, *, sign_after_generation=False):
        self.sign_after_generation = sign_after_generation
        self.initial_prompt = ""
        self.offered_tools = set()

    def initial_tool_history(self, prompt):
        self.initial_prompt = prompt
        return []

    def propose_step(self, history, tools):
        self.offered_tools = set(tools)
        if not history:
            return ToolStep(
                [],
                [
                    ProposedToolCall(
                        "gen", "GenerateImageTool", '{"prompt":"blue"}'
                    )
                ],
            )
        first_result = history[0]
        if self.sign_after_generation and len(history) == 1:
            artifact_id = first_result["artifacts"][0]["artifact_id"]
            return ToolStep(
                [],
                [
                    ProposedToolCall(
                        "sign", "SignImageTool", {"artifact_id": artifact_id}
                    )
                ],
            )
        return ToolStep([], content="I signed the image.")

    def format_tool_results(self, results):
        return [result.value for result in results]


@pytest.fixture
def signing_context():
    provider = InMemoryKeyProvider()
    private_key = Ed25519PrivateKey.generate()
    ref = asyncio.run(
        provider.import_key(
            KeySpec(
                klass=KeyClass.asymmetric,
                alg=KeyAlg.ED25519,
                uses=(KeyUse.SIGN, KeyUse.VERIFY),
                export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            ),
            private_key.private_bytes_raw(),
            public=private_key.public_key().public_bytes_raw(),
        )
    )
    return provider, ref.kid, private_key.public_key().public_bytes_raw()


def make_toolkit(signing_context, *, policy, storage=None):
    provider, kid, _ = signing_context
    storage = storage if storage is not None else MemoryStorageAdapter()
    generate = GenerateImageTool(
        model=ImageModel(), storage=storage, scope="tests"
    )
    sign = SignImageTool(
        storage=storage,
        scope="tests",
        key_provider=provider,
        config=ImageSigningConfig(
            key_ref=kid, algorithm="EdDSA", metadata={"issuer": "Test Studio"}
        ),
    )
    return ImageToolkit(
        generate_tool=generate, sign_tool=sign, signing_policy=policy
    )


def verify(image, sidecar, public_key):
    return asyncio.run(
        verify_image_signature(
            image,
            sidecar,
            signer=MediaSigner(),
            algorithm="EdDSA",
            verify_options={"ed_pubkeys": [public_key]},
        )
    )


@pytest.mark.i9n
@pytest.mark.parametrize("agent_class", [ImageToolAgent, ImageSkillAgent])
@pytest.mark.parametrize("async_entry", [False, True])
def test_always_signs_each_image_and_authenticates_metadata(
    signing_context, agent_class, async_entry
):
    toolkit = make_toolkit(signing_context, policy="always")
    llm = ScriptedModel()
    agent = agent_class(llm=llm, toolkit=toolkit)
    if async_entry:
        result = asyncio.run(agent.aexec("Generate an image"))
    else:
        result = agent.exec("Generate an image")

    assert [entry["signing_status"] for entry in result.images] == [
        "signed",
        "signed",
    ]
    assert len(result.signing_results) == 2
    signature = result.signing_results[0]
    artifact_id = signature["artifact_id"]
    image = toolkit.read_image(artifact_id)
    sidecar = toolkit.read_signature(artifact_id, signature["signature_id"])
    assert verify(image, sidecar, signing_context[2])
    altered = json.loads(sidecar)
    assert altered["manifest"]["metadata"] == {"issuer": "Test Studio"}
    altered["manifest"]["metadata"]["issuer"] = "Different issuer"
    assert not verify(image, json.dumps(altered).encode(), signing_context[2])
    assert not verify(
        image[:-1] + bytes([image[-1] ^ 1]), sidecar, signing_context[2]
    )
    other_public_key = (
        Ed25519PrivateKey.generate().public_key().public_bytes_raw()
    )
    assert not verify(image, sidecar, other_public_key)
    assert toolkit.sign_tool(artifact_id) == signature

    other_scope_tool = toolkit.sign_tool.model_copy(update={"scope": "other"})
    assert other_scope_tool(artifact_id) == {"status": "artifact_unavailable"}
    if agent_class is ImageSkillAgent:
        assert llm.offered_tools == {"GenerateImageTool"}


@pytest.mark.i9n
def test_agent_decides_uses_tool_results_and_explicit_skills(signing_context):
    toolkit = make_toolkit(signing_context, policy="agent_decides")
    unsigned = ImageToolAgent(llm=ScriptedModel(), toolkit=toolkit).exec(
        "Generate an image"
    )
    assert unsigned.message == "I signed the image."
    assert [image["signing_status"] for image in unsigned.images] == [
        "unsigned",
        "unsigned",
    ]
    assert unsigned.signing_results == []

    llm = ScriptedModel(sign_after_generation=True)
    signed = ImageSkillAgent(llm=llm, toolkit=toolkit).exec(
        "Make a blue square", skill_names=["image-generation", "image-signing"]
    )
    assert llm.offered_tools == {"GenerateImageTool", "SignImageTool"}
    assert "Image workflow instructions" in llm.initial_prompt
    assert [image["signing_status"] for image in signed.images] == [
        "signed",
        "unsigned",
    ]
    assert len(signed.signing_results) == 1


@pytest.mark.i9n
def test_failed_batch_is_private_and_retry_does_not_regenerate(
    signing_context, monkeypatch
):
    toolkit = make_toolkit(signing_context, policy="always")
    sign_staged = SignImageTool.sign_staged
    attempted = []

    def fail_second(tool, artifact_id):
        attempted.append(artifact_id)
        if len(attempted) == 2:
            raise RuntimeError("signer offline")
        return sign_staged(tool, artifact_id)

    monkeypatch.setattr(SignImageTool, "sign_staged", fail_second)
    agent = ImageToolAgent(llm=ScriptedModel(), toolkit=toolkit)
    result = agent.exec("Generate an image")
    assert result.images == []
    assert result.signing_results == []
    assert result.errors[0]["status"] == "signing_failed"
    assert len(result.retry_batch_ids) == 1
    for artifact_id in attempted:
        with pytest.raises(FileNotFoundError):
            toolkit.read_image(artifact_id)
        assert toolkit.sign_tool(artifact_id) == {
            "status": "artifact_unavailable"
        }

    signed = toolkit.retry_signing(result.retry_batch_ids[0])
    assert signed["status"] == "signed"
    assert toolkit.generate_tool.model.calls == 1
    assert len(signed["signatures"]) == 2


@pytest.mark.i9n
def test_signed_files_are_readable_after_reopening_storage(
    signing_context, tmp_path
):
    toolkit = make_toolkit(
        signing_context, policy="always", storage=FileStorageAdapter(tmp_path)
    )
    result = toolkit.generate_tool("paint")
    signature = result["signatures"][0]
    artifact_id, signature_id = (
        signature["artifact_id"],
        signature["signature_id"],
    )
    reopened = make_toolkit(
        signing_context, policy="always", storage=FileStorageAdapter(tmp_path)
    )
    assert verify(
        reopened.read_image(artifact_id),
        reopened.read_signature(artifact_id, signature_id),
        signing_context[2],
    )


@pytest.mark.i9n
def test_standard_openai_tool_step_model_dispatches_image_tool(
    signing_context, monkeypatch
):
    module = pytest.importorskip(
        "swarmauri_standard.tool_llms.OpenAIToolModel"
    )
    calls = []

    def post(url, *, headers, json, timeout):
        calls.append(json)
        if len(calls) == 1:
            names = {tool["function"]["name"] for tool in json["tools"]}
            assert names == {"GenerateImageTool", "SignImageTool"}
            message = {
                "role": "assistant",
                "tool_calls": [
                    {
                        "id": "call-1",
                        "type": "function",
                        "function": {
                            "name": "GenerateImageTool",
                            "arguments": '{"prompt":"blue square"}',
                        },
                    }
                ],
            }
        else:
            assert json["messages"][-1]["tool_call_id"] == "call-1"
            assert "signature_id" in json["messages"][-1]["content"]
            message = {"role": "assistant", "content": "Artwork ready."}
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"choices": [{"message": message}]},
        )

    monkeypatch.setattr(httpx, "post", post)
    agent = ImageToolAgent(
        llm=module.OpenAIToolModel(api_key="test"),
        toolkit=make_toolkit(signing_context, policy="always"),
    )
    result = agent.exec("Generate an image")
    assert result.message == "Artwork ready."
    assert len(result.signing_results) == 2
