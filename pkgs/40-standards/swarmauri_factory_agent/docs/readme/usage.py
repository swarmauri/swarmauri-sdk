from swarmauri_factory_agent import AgentFactory

item = AgentFactory()
assert item.type == "AgentFactory"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
