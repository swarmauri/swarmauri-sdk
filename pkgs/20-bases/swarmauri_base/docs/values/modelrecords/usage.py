from swarmauri_base.models import GenerationRequest

item = GenerationRequest("Summarize the report", max_tokens=80)
assert item.max_tokens == 80
restored = GenerationRequest(**item.to_payload())
assert restored == item
