from swarmauri_base.mre_crypto import RecipientInfo

item = RecipientInfo("recipient", 1, "example", b"wrapped")
assert type(item)(**item.to_payload()) == item
