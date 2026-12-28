from swarmauri_base.crypto.enums import KeyState, KeyUse, KeyType
from swarmauri_cryptorecords_default import KeySummary

item = KeySummary(
    "demo", None, KeyType.OPAQUE, KeyState.ENABLED, 1, (KeyUse.SIGN,), {}
)
assert type(item)(**item.to_payload()) == item
