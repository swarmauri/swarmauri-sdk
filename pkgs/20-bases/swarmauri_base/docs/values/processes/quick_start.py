from swarmauri_base.processes import ProcessRequest

item = ProcessRequest(("echo", "ok"))
assert type(item)(**item.to_payload()) == item
