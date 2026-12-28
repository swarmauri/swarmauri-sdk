"""Portable domain behavior in an installation with no component runtime."""

import subprocess
import sys
import pytest
from pydantic import ValidationError
from swarmauri_values.billing import InvoiceSpec, InvoiceLineItemSpec
from swarmauri_values.delegation import Grant, DelegatedCredential
from swarmauri_values.permissions import Permission
from swarmauri_values.documents import Document
from swarmauri_values.vectors import Vector
from swarmauri_values.messages import Message
from swarmauri_values.tools import Parameter, ApprovalSettings
from swarmauri_values.live_models.inputs import AudioInput
from swarmauri_values.live_models.events import AudioDeltaEvent
from swarmauri_values.model_providers import ProviderConnectionConfig
from swarmauri_values.models import GenerationRequest
from swarmauri_values.experiments import ExperimentPlan

pytestmark = pytest.mark.unit


def test_restart():
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import swarmauri_values as v,sys,pkgutil,importlib
for module in pkgutil.walk_packages(v.__path__,v.__name__+'.'):
    importlib.import_module(module.name)
from swarmauri_values.documents import Document
d=Document.model_validate_json(sys.argv[1])
assert d.id=='original' and d.embedding.value==[2**60+1,0.25]
assert not {'swarmauri_base','swarmauri_standard','numpy'} & sys.modules.keys()
""",
            Document(
                id="original",
                content="sample",
                embedding=Vector(value=[2**60 + 1, 0.25]),
            ).model_dump_json(),
        ],
        check=True,
    )


def test_document_vector():
    v = Vector(value=[2**60 + 1, 1])
    assert v.shape == (2,)
    with pytest.raises(ValueError):
        v.dot(Vector(value=[1]))
    d = Document(content="sample", embedding=v, metadata={"version": 2})
    assert Document.model_validate_json(d.model_dump_json()) == d


def test_messages_do_not_read_attachments(tmp_path):
    path = str(tmp_path / "missing.png")
    m = Message.model_validate(
        {
            "role": "user",
            "content": [{"type": "image_url", "image_url": {"url": path}}],
        }
    )
    assert m.content[0]["image_url"]["url"] == path
    assert Message.model_validate_json(m.model_dump_json()) == m


def test_tenant_and_revocation():
    p = Permission("read", "document", "tenant")
    g = Grant("g", "task", "owner", "holder", "tenant", (p,), 100, 1)
    with pytest.raises(ValueError):
        g.revised(tenant="different")
    revoked = g.revised(revoked=True, revision=2)
    assert Grant.model_validate_json(revoked.model_dump_json()).revoked is True
    credential = DelegatedCredential(revoked, "synthetic-secret")
    assert "synthetic-secret" not in str(credential.public_payload())
    assert not g.revoked


def test_nested_invoice():
    invoice = InvoiceSpec(
        payload={
            "customer_id": "abc",
            "line_items": [{"amount_minor": 150, "currency": "usd"}],
        }
    )
    assert isinstance(invoice.line_items[0], InvoiceLineItemSpec)
    assert (
        InvoiceSpec(**invoice.to_payload()).line_items[0].amount_minor == 150
    )


@pytest.mark.parametrize("cls", [AudioInput, AudioDeltaEvent])
def test_binary_stream_roundtrip(cls):
    chunk = cls(payload=bytes([0, 255]))
    assert cls.model_validate_json(chunk.model_dump_json()) == chunk
    with pytest.raises(ValidationError):
        cls(payload=b"", sample_rate=0)


def test_provider_and_tool_data():
    for url in (
        "https://user:pass@example.org",
        "https://example.org/?secret=1",
    ):
        with pytest.raises(ValidationError):
            ProviderConnectionConfig(endpoint=url)
    with pytest.raises(ValidationError):
        ExperimentPlan(candidates=("one",), evaluate=lambda x: x)
    with pytest.raises(ValidationError):
        ApprovalSettings(timeout=0)
    with pytest.raises(ValueError):
        GenerationRequest("prompt", max_tokens=0)
    p = Parameter(
        name="items",
        input_type="array",
        description="",
        items={"type": "object", "properties": {"count": {"type": "integer"}}},
    )
    assert Parameter.model_validate_json(p.model_dump_json()).items == p.items


def test_live_data_legacy_names_and_tags():
    from swarmauri_values.live_models import (
        LiveEventBase,
        LiveInputBase,
        LiveEventData,
        LiveInputData,
    )

    assert LiveEventData is LiveEventBase
    assert LiveInputData is LiveInputBase
    for cls, tag in [
        (LiveInputData, "LiveInputBase"),
        (LiveEventData, "LiveEventBase"),
    ]:
        assert cls.model_validate({"type": tag}).model_dump()["type"] == tag
