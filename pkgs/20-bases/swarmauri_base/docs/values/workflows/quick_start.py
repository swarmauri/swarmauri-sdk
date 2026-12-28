from swarmauri_base.workflows import NodeDefinition

item = NodeDefinition("start", "docs")
assert type(item)(**item.to_payload()) == item
