from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass

item = KeySpec(
    KeyClass.asymmetric,
    KeyAlg.ED25519,
    (KeyUse.SIGN,),
    ExportPolicy.PUBLIC_ONLY,
)
assert item.revised(label="demo").label == "demo"
assert type(item)(**item.to_payload()) == item
