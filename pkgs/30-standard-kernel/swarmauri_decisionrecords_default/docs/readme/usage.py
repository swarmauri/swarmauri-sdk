from swarmauri_decisionrecords_default import (
    Decision,
    DecisionObservation,
    PendingInteraction,
)

item = Decision("advance", target="review")
view = DecisionObservation("task", "Review", (), (item,))
pending = PendingInteraction("ask", item)
assert pending.decision in view.allowed
assert DecisionObservation(**view.to_payload()) == view
