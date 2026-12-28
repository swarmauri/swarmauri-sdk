from swarmauri_base.pop import CnfBinding, HttpParts, PoPVerifyPolicy
from swarmauri_base.pop.enums import BindType

item = HttpParts("GET", "https://example.org", {})
binding = CnfBinding(BindType.JKT, "example")
policy = PoPVerifyPolicy()
assert binding.bind_type == BindType.JKT and not policy.require_ath
assert type(item)(**item.to_payload()) == item
