from swarmauri_knowledgearchive_capability import CapabilityKnowledgeArchive

a = CapabilityKnowledgeArchive()
a.record("v1", {"x": False})
a.record("v2", {"x": True})
print(a.snapshot()["v1"]["x"])
