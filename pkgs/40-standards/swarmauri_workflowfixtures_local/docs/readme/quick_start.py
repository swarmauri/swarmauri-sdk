from swarmauri_workflowfixtures_local import ScriptedDocumentModel

print(ScriptedDocumentModel("doc:123")([], [])["tool_calls"][0]["function"])
