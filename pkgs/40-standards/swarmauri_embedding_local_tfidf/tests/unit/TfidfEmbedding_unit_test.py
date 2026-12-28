from pathlib import Path

import pytest

from swarmauri_embedding_local_tfidf import TfidfEmbedding


@pytest.mark.unit
def test_ubc_resource():
    def test():
        assert TfidfEmbedding().resource == "Embedding"

    test()


@pytest.mark.unit
def test_ubc_type():
    assert TfidfEmbedding().type == "TfidfEmbedding"


@pytest.mark.unit
def test_serialization():
    embedder = TfidfEmbedding()
    assert (
        embedder.id
        == TfidfEmbedding.model_validate_json(embedder.model_dump_json()).id
    )


@pytest.mark.unit
def test_fit_transform():
    embedder = TfidfEmbedding()
    documents = ["test", "test1", "test2"]
    embedder.fit_transform(documents)
    assert documents == embedder.extract_features()


@pytest.mark.unit
def test_save_and_load_model(tmp_path: Path) -> None:
    embedder = TfidfEmbedding.model_validate({})
    embedder.fit(["red green blue", "red green", "red"])
    query = ["red green blue blue"]
    expected = embedder.transform(query)[0].value

    path = tmp_path / "tfidf.joblib"
    embedder.save_model(str(path))
    assert path.is_file()

    restored = TfidfEmbedding.model_validate({})
    restored.load_model(str(path))
    assert restored.extract_features() == embedder.extract_features()
    assert restored.transform(query)[0].value == expected


@pytest.mark.unit
def test_infer_vector():
    embedder = TfidfEmbedding()
    documents = ["test", "test1", "test2"]
    embedder.fit_transform(documents)
    assert embedder.infer_vector("hi", documents).value == [
        1.3862943611198906,
        0.0,
        0.0,
        0.0,
    ]


@pytest.mark.unit
def test_infer_vector_append_default():
    embedder = TfidfEmbedding()
    documents = ["test", "test1", "test2"]
    original = documents.copy()

    vector = embedder.infer_vector("hi", documents)

    assert documents == original + ["hi"]
    assert vector.value == [
        1.3862943611198906,
        0.0,
        0.0,
        0.0,
    ]


@pytest.mark.unit
def test_infer_vector_append_explicit():
    embedder = TfidfEmbedding()
    documents = ["test", "test1", "test2"]
    original = documents.copy()

    vector = embedder.infer_vector("hi", documents, append=True)

    assert documents == original + ["hi"]
    assert vector.value == [
        1.3862943611198906,
        0.0,
        0.0,
        0.0,
    ]


@pytest.mark.unit
def test_infer_vector_append_disabled_repeated_calls():
    embedder = TfidfEmbedding()
    documents = ["test", "test1", "test2"]
    original = documents.copy()

    first = embedder.infer_vector("hi", documents, append=False)
    assert documents == original

    second = embedder.infer_vector("hi", documents, append=False)
    assert documents == original

    third = embedder.infer_vector("hi", documents, append=False)
    assert documents == original

    assert first.value == second.value == third.value


@pytest.mark.unit
def test_infer_vector_append_modes_equivalent():
    embedder = TfidfEmbedding()
    query = "hi there"
    corpus = ["test", "test1", "test2"]

    appended_documents = corpus.copy()
    appended = embedder.infer_vector(query, appended_documents)

    untouched_documents = corpus.copy()
    not_appended = embedder.infer_vector(
        query, untouched_documents, append=False
    )

    assert appended.value == not_appended.value
    assert appended_documents == corpus + [query]
    assert untouched_documents == corpus
    assert any(value != 0.0 for value in not_appended.value)
