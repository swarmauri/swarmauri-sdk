import pytest
from swarmauri_base.knowledge_archives import KnowledgeArchiveBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource(
            "swarmauri.knowledge_archives"
        )
        is KnowledgeArchiveBase
    )
