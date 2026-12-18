from swarmauri_knowledgearchive_negative import NegativeKnowledgeArchive

a = NegativeKnowledgeArchive(scope="v1")
a.record("patch", "test failed")
print(a.excludes("patch", "v2"))
