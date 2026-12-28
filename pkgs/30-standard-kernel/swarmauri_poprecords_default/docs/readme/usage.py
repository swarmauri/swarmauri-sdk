from swarmauri_base.pop.enums import BindType
from swarmauri_poprecords_default import HttpParts, CnfBinding, PoPVerifyPolicy

item = HttpParts("GET", "https://example.org", {})
binding = CnfBinding(BindType.JKT, "example")
policy = PoPVerifyPolicy()
assert binding.bind_type == BindType.JKT and not policy.require_ath
assert type(item)(**item.to_payload()) == item
