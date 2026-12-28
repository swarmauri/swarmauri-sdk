from swarmauri_signingrecords_default import (
    Signature,
    SignIntent,
    VerifyIntent,
)

item = Signature("demo", 1, "jws", "detached", "example", b"artifact")
sign = SignIntent("jws", "detached", "example")
verify = VerifyIntent("jws", "detached")
assert item["sig"] == item.artifact
assert sign.mode == verify.mode == item.mode
assert type(item)(**item.to_payload()) == item
