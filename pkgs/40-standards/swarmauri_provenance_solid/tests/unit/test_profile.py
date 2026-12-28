from hashlib import sha256
import httpx
import pytest
from swarmauri_standard.records.provenance import SignedArtifact, Artifact
from swarmauri_provenance_solid import SolidProvenance


@pytest.mark.unit
@pytest.mark.asyncio
async def test_solid_binary_resource_url():
    pod = "https://pod.example/evidence/"
    store = {}

    def serve(request):
        assert request.headers["Authorization"] == "Bearer test"
        if request.method == "PUT":
            assert request.headers["If-None-Match"] == "*"
            if request.url in store:
                return httpx.Response(412)
            store[request.url] = request.content
            return httpx.Response(201)
        return httpx.Response(200, content=store[request.url])

    provider = SolidProvenance()
    signed = SignedArtifact(
        Artifact(b"private", "text/plain", "file"), b"evidence"
    )
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(serve),
        headers={"Authorization": "Bearer test"},
    ) as client:
        digest = await provider.publish(client, pod, signed)
        assert digest == sha256(signed.evidence).hexdigest()
        assert await provider.fetch(client, pod, digest) == signed.evidence
        with pytest.raises(httpx.HTTPStatusError):
            await provider.publish(client, pod, signed)
        with pytest.raises(ValueError, match="byte limit"):
            await provider.fetch(client, pod, digest, max_bytes=1)
        store[provider.resource_url(pod, digest)] = b"bad"
        with pytest.raises(ValueError, match="digest mismatch"):
            await provider.fetch(client, pod, digest)
        with pytest.raises(ValueError):
            await provider.fetch(client, pod, "../other")
        with pytest.raises(ValueError):
            await provider.publish(client, "http://pod.example/", signed)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_no_redirects():
    def redirect(request):
        assert request.url.host == "pod.example"
        return httpx.Response(
            307, headers={"location": "https://elsewhere.example/"}
        )

    async with httpx.AsyncClient(
        transport=httpx.MockTransport(redirect), follow_redirects=True
    ) as client:
        with pytest.raises(httpx.HTTPStatusError):
            await SolidProvenance().fetch(
                client, "https://pod.example/", "0" * 64
            )
