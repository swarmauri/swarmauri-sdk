"""Shared provider checks, run inside each isolated member environment."""

from dataclasses import replace
from importlib.metadata import distribution

import pytest
from swarmauri_core.crypto.types import KeyUse
from swarmauri_core.provenance import IProvenance, Status


async def exercise(provider, artifact, key, policy, wrong_policy, tamper):
    assert isinstance(provider, IProvenance)
    assert provider.resource == "Provenance"
    dist = distribution(provider.__module__.split(".")[0])
    assert dist.version
    assert any(
        ep.group == "swarmauri.provenance" and ep.load() is type(provider)
        for ep in dist.entry_points
    )
    assert (await provider.verify(artifact)).status == Status.ABSENT
    manifest = await provider.create(artifact, {"issuer": "Studio"})
    with pytest.raises(ValueError):
        await provider.sign(artifact, manifest, replace(key, uses=(KeyUse.VERIFY,)))
    signed = await provider.sign(artifact, manifest, key)
    assert provider.supports().embedded == (signed.evidence is None)
    inspected = await provider.inspect(signed.artifact, evidence=signed.evidence)
    assert "Studio" in str(inspected.data)
    result = await provider.verify(
        signed.artifact, evidence=signed.evidence, policy=policy
    )
    assert result.trusted, result
    wrong = await provider.verify(
        signed.artifact, evidence=signed.evidence, policy=wrong_policy
    )
    assert wrong.status in {Status.INVALID, Status.VALID_UNTRUSTED}, wrong
    modified = replace(signed.artifact, content=tamper(signed.artifact.content))
    result = await provider.verify(modified, evidence=signed.evidence, policy=policy)
    assert result.status == Status.INVALID, result
    if signed.evidence is None:
        assert b"Studio" in signed.artifact.content
        altered = replace(
            signed.artifact,
            content=signed.artifact.content.replace(b"Studio", b"Forged"),
        )
        result = await provider.verify(altered, policy=policy)
    else:
        import base64
        import json

        if provider.supports().format == "vc+jwt":
            header, body, signature = signed.evidence.split(b".")
            decoded = base64.urlsafe_b64decode(body + b"===")
            body = base64.urlsafe_b64encode(
                decoded.replace(b"Studio", b"Forged")
            ).rstrip(b"=")
            forged = b".".join([header, body, signature])
            assert (
                await provider.verify(artifact, evidence=forged, policy=policy)
            ).status == Status.INVALID
            return signed
        record = json.loads(signed.evidence)
        if "manifest" in record:
            record["manifest"]["metadata"] = json.loads(
                json.dumps(record["manifest"]["metadata"]).replace("Studio", "Forged")
            )
        else:
            record["payload"] = base64.b64encode(
                base64.b64decode(record["payload"]).replace(b"Studio", b"Forged")
            ).decode()
        result = await provider.verify(
            artifact, evidence=json.dumps(record).encode(), policy=policy
        )
    assert result.status == Status.INVALID, result
    return signed
