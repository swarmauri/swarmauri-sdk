import json
from hashlib import sha256
import pytest
from rdflib import Graph, URIRef
from rdflib.namespace import PROV, RDF
from swarmauri_standard.records.provenance import Artifact
from swarmauri_provenance_w3c import W3cProvenance


@pytest.mark.unit
@pytest.mark.asyncio
async def test_rdf_interoperability():
    provider = W3cProvenance(
        agent="https://example.org/person",
        activity="urn:uuid:1234",
        source="https://example.org/raw",
    )
    artifact = Artifact(b"derived", "text/plain", "file.txt")
    manifest = await provider.create(artifact, {"title": "Test"})
    graph = Graph().parse(
        data=json.dumps(manifest.data["metadata"]), format="json-ld"
    )
    entity = URIRef("urn:sha256:" + sha256(artifact.content).hexdigest())
    assert (entity, RDF.type, PROV.Entity) in graph
    assert (entity, PROV.wasGeneratedBy, URIRef(provider.activity)) in graph
    assert (entity, PROV.wasDerivedFrom, URIRef(provider.source)) in graph
    assert (
        URIRef(provider.activity),
        PROV.wasAssociatedWith,
        URIRef(provider.agent),
    ) in graph
    assert (
        URIRef(provider.activity),
        PROV.used,
        URIRef(provider.source),
    ) in graph
    assert not provider.model_copy(update={"agent": "urn:other"}).matches(
        artifact, manifest.data
    )
