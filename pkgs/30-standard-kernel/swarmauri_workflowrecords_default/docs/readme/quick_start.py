from swarmauri_workflowrecords_default import NodeDefinition

item = NodeDefinition("start", "docs")
assert type(item)(**item.to_payload()) == item
