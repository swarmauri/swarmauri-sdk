def test_document_call(document_model_factory):
    model = document_model_factory("doc:123")
    call = model([], [])["tool_calls"][0]["function"]
    assert call["name"] == "ReadDocument"
