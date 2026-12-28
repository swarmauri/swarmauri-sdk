"""Test family obligations separately from optional provider operations."""

import asyncio
import inspect

import pytest

from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.certs.CertServiceBase import CertServiceBase
from swarmauri_base.chains.PromptContextChainBase import PromptContextChainBase
from swarmauri_base.crypto.CryptoBase import CryptoBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.prompts.PromptGeneratorBase import PromptGeneratorBase
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_base.skills.LocalSkillMixin import LocalSkillMixin

pytestmark = pytest.mark.unit


def test_mandatory_contracts_and_async_bridge():
    assert inspect.isabstract(AgentBase)

    class SyncAgent(AgentBase):
        llm: None = None

        def exec(self, input_data, llm_kwargs=None):
            return input_data, llm_kwargs

    assert asyncio.run(SyncAgent().aexec("a", {"b": 1})) == ("a", {"b": 1})


def test_optional_capabilities_fail_closed():
    class ParseOnly(CertServiceBase):
        def supports(self):
            return {"features": ("parse",)}

    class Wrapper(CryptoBase):
        def supports(self):
            return {"encrypt": ("example",)}

    with pytest.raises(NotImplementedError, match="wrap unsupported"):
        asyncio.run(Wrapper().wrap(None, aad=b"context"))
    with pytest.raises(NotImplementedError, match="unwrap unsupported"):
        asyncio.run(Wrapper().unwrap(None, None, aad=b"context"))
    with pytest.raises(NotImplementedError):
        asyncio.run(ParseOnly().sign_cert())
    with pytest.raises(RuntimeError, match="advertises"):
        asyncio.run(ParseOnly().parse_cert())
    with pytest.raises(RuntimeError, match="Advertised"):
        asyncio.run(Wrapper().encrypt(None, b""))
    with pytest.raises(NotImplementedError):
        asyncio.run(Wrapper().decrypt(None, None))


def test_envelope_requires_opt_in_and_canonicalization():
    class BytesOnly(SigningBase):
        def supports(self):
            return {"signs": ("bytes",)}

        async def sign_bytes(self, key, payload, **kwargs):
            return [payload]

        async def verify_bytes(self, payload, signatures, **kwargs):
            return signatures == [payload]

    class Structured(BytesOnly):
        def supports(self):
            return {"signs": ("envelope",), "verifies": ("envelope",)}

        async def canonicalize_envelope(self, env, **kwargs):
            return env["data"]

    with pytest.raises(NotImplementedError):
        asyncio.run(BytesOnly().sign_envelope(None, {}))
    signer = Structured()
    message = {"data": b"test"}
    result = asyncio.run(signer.sign_envelope(None, message))
    assert result == [b"test"]
    assert asyncio.run(signer.verify_envelope(message, result))


def test_prompt_and_skill_call_shapes(tmp_path):
    resolve = PromptContextChainBase.resolve_dependencies
    assert resolve(None, matrix=[["a"], ["b", "c"]], sequence_index=1) == [
        0,
        1,
    ]
    assert resolve(None, sequence=["a"]) == [0]
    prompt = PromptGeneratorBase(template="{name}", variables={"name": "a"})
    assert prompt.generate_prompt() == "a"
    assert prompt.generate_prompt(name="b") == "b"
    assert prompt.generate_prompt({"name": "c"}) == "c"
    assert LocalSkillMixin.discover(source=tmp_path) == []
    assert LocalSkillMixin.discover(roots=tmp_path) == []


def test_measurement_reads_do_not_recompute():
    class Count(ScalarMeasurementBase):
        def calculate(self, data):
            return len(data)

    class Ratio(FractionMeasurementBase):
        @staticmethod
        def event(value):
            return value

    scalar = Count()
    assert scalar([1, 2]) == scalar() == 2
    fraction = Ratio()
    with pytest.raises(ValueError):
        fraction.calculate()
    assert (
        fraction.calculate([(True,), (False,)]) == fraction.calculate() == 0.5
    )
