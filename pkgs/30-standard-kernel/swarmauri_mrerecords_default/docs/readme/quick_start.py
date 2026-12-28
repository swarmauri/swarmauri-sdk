from swarmauri_mrerecords_default import RecipientInfo

item = RecipientInfo("recipient", 1, "example", b"wrapped")
assert type(item)(**item.to_payload()) == item
