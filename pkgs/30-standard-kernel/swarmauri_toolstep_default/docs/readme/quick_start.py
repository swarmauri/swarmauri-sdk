from swarmauri_toolstep_default import ProposedToolCall

item = ProposedToolCall("call", "lookup", {"id": 1})
assert type(item)(**item.to_payload()) == item
