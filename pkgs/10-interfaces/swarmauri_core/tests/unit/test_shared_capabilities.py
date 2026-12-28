import pytest
from swarmauri_core.vector_stores.IVectorStoreConnection import (
    IVectorStoreConnection,
)
from swarmauri_core.vector_stores.ICloudVectorStore import ICloudVectorStore
from swarmauri_core.vector_stores.IPersistentVectorStore import (
    IPersistentVectorStore,
)
from swarmauri_core.document_stores.IDocumentRetrieve import IDocumentRetrieve
from swarmauri_core.retrievers.IRetriever import IRetriever
from swarmauri_core.prompt_templates.IPromptTemplate import IPromptTemplate
from swarmauri_core.prompts.ITemplate import ITemplate
from swarmauri_core.prediction import IPredict
from importlib import import_module


@pytest.mark.unit
def test_shared_capability_contracts():
    assert IDocumentRetrieve.retrieve is IRetriever.retrieve
    for kind in [ICloudVectorStore, IPersistentVectorStore]:
        assert issubclass(kind, IVectorStoreConnection)
        assert kind.__abstractmethods__ == {"connect", "disconnect"}
    assert (
        IPromptTemplate.__abstractmethods__
        == ITemplate.__abstractmethods__ | {"__call__"}
    )
    for family in ["llms", "ocrs", "sst", "tts"]:
        cls = import_module(f"swarmauri_core.{family}.IPredict").IPredict
        assert issubclass(cls, IPredict)
        assert cls.__abstractmethods__ == {
            "predict",
            "apredict",
            "stream",
            "astream",
            "batch",
            "abatch",
        }
