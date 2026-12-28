import inspect
import pytest
from swarmauri_core.knowledge_archives import IKnowledgeArchive


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IKnowledgeArchive)
    with pytest.raises(TypeError):
        IKnowledgeArchive()
