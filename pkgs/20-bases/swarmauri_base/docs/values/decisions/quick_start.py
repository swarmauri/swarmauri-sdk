from swarmauri_base.decisions import Decision

item = Decision("advance", target="review")
assert type(item)(**item.to_payload()) == item
