from swarmauri_intent_default import Intent

item = Intent("read")
prompt = Intent(None, question="Which document?")
assert prompt.operation is None
assert item.operation == "read"
