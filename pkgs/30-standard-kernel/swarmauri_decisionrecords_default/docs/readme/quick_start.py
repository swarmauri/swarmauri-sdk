from swarmauri_decisionrecords_default import Decision

item = Decision("advance", target="review")
assert type(item)(**item.to_payload()) == item
