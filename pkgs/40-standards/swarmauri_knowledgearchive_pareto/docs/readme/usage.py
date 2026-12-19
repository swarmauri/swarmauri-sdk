from swarmauri_knowledgearchive_pareto import ParetoKnowledgeArchive

a = ParetoKnowledgeArchive()
a.record("v1", {"x": False})
a.record("v2", {"x": True})
print(a.snapshot()["v1"]["x"])
