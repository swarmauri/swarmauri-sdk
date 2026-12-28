from swarmauri_base.crypto.enums import KeyState, KeyUse, KeyType, ExportPolicy
from swarmauri_standard.records.crypto import (
    KeySummary,
    KeyVersionInfo,
    KeyDescriptor,
    KeySummaryPage,
    CryptoKeyRef,
    AEADCiphertext,
    WrappedKey,
)

item = KeySummary(
    "demo", None, KeyType.OPAQUE, KeyState.ENABLED, 1, (KeyUse.SIGN,), {}
)
version = KeyVersionInfo(1, 10.0, KeyState.ENABLED)
descriptor = KeyDescriptor(
    "demo",
    None,
    KeyType.OPAQUE,
    KeyState.ENABLED,
    1,
    (KeyUse.SIGN,),
    ExportPolicy.NONE,
    {},
    (KeyVersionInfo(1, 10.0, KeyState.ENABLED),),
)
page = KeySummaryPage(
    (
        KeySummary(
            "demo",
            None,
            KeyType.OPAQUE,
            KeyState.ENABLED,
            1,
            (KeyUse.SIGN,),
            {},
        ),
    )
)
key = CryptoKeyRef(
    "demo", 1, KeyType.OPAQUE, (KeyUse.SIGN,), ExportPolicy.NONE
)
ciphertext = AEADCiphertext("demo", 1, "example", b"nonce", b"data", b"tag")
wrapped = WrappedKey("demo", 1, "example", b"wrapped")
assert item == page.items[0] and version in descriptor.versions
assert key.key_type == item.key_type
assert ciphertext.kid == wrapped.kek_kid
assert type(item)(**item.to_payload()) == item
