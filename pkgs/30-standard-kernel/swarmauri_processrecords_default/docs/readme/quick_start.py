from swarmauri_processrecords_default import ProcessRequest

item = ProcessRequest(("echo", "ok"))
assert type(item)(**item.to_payload()) == item
