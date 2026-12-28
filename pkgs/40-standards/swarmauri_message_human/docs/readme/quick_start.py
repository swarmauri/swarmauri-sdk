from swarmauri_message_human import HumanMessage

item = HumanMessage(content="Hello")
assert item.type == "HumanMessage"
