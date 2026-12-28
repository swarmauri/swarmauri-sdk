from swarmauri_base.mre_crypto import MultiRecipientEnvelope, RecipientInfo

item = RecipientInfo("recipient", 1, "example", b"wrapped")
envelope = MultiRecipientEnvelope(
    "example",
    b"nonce",
    b"data",
    b"tag",
    (RecipientInfo("recipient", 1, "example", b"wrapped"),),
)
assert envelope.recipients == (item,)
assert type(item)(**item.to_payload()) == item
