from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import KeyUse, ExportPolicy
from swarmauri_keyspec_default import KeySpec

item = KeySpec(
    KeyClass.asymmetric,
    KeyAlg.ED25519,
    (KeyUse.SIGN,),
    ExportPolicy.PUBLIC_ONLY,
)
assert item.revised(label="demo").label == "demo"
assert type(item)(**item.to_payload()) == item
