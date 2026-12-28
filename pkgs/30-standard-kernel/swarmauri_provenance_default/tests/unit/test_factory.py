"""Check unique factory discovery for the domain contracts."""

from importlib.metadata import distribution
from swarmauri_base._record_factory import record_factory


def test_default_factories():
    package = distribution("swarmauri_provenance_default")
    assert package.version == "0.1.0"
    expected = {
        "swarmauri.artifacts": ["Artifact"],
        "swarmauri.provenance_manifests": ["ProvenanceManifest"],
        "swarmauri.signed_artifacts": ["SignedArtifact"],
        "swarmauri.provenance_capabilities": ["ProvenanceCapabilities"],
        "swarmauri.verification_policies": ["VerificationPolicy"],
        "swarmauri.verification_results": ["VerificationResult"],
    }
    for group, names in expected.items():
        for name in names:
            (entry,) = package.entry_points.select(group=group, name=name)
            cls = entry.load()
            (base,) = cls.__bases__
            assert record_factory(base, group) is cls
