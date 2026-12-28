from swarmauri_message_system import SystemMessage

item = SystemMessage(content="Reply briefly.")
assert item.type == "SystemMessage"
