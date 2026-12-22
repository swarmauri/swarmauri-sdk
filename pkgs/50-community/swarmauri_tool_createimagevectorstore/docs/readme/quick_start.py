from swarmauri_tool_createimagevectorstore import CreateImageVectorStoreTool

creator = CreateImageVectorStoreTool()
summary = creator([{"id": "beach", "embedding": [1.0, 0.0]}])
print(summary["count"], summary["dimensions"])
