from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool

creator = CreateImageVectorStoreTool()
creator.call(
    [
        {"id": "sea", "embedding": [3, 0], "metadata": {"scene": "coast"}},
        {"id": "peak", "embedding": [0, 4], "uri": "photos/peak.png"},
    ]
)
store = creator.vector_store
if store is not None:
    hit = store.retrieve_by_vector([0.1, 1.0], top_k=1)[0]
    print(hit["id"], hit["uri"])
