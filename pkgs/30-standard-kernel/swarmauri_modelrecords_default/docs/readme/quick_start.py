from swarmauri_modelrecords_default import GenerationRequest

item = GenerationRequest("Summarize the report", max_tokens=80)
assert item.max_tokens == 80
