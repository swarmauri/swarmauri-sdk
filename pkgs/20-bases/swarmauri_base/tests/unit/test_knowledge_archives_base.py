import pytest
from swarmauri_base.knowledge_archives import KnowledgeArchiveBase
from swarmauri_core.knowledge_archives import IKnowledgeArchive


@pytest.mark.unit
def test_resource():
    assert issubclass(KnowledgeArchiveBase, IKnowledgeArchive)
    assert (
        KnowledgeArchiveBase.model_fields["resource"].default
        == "KnowledgeArchive"
    )
