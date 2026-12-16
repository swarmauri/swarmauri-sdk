---
name: human-interaction
description: Ask focused questions and separate user intent from permission to act.
metadata:
  triggers: "ask, clarify, confirm, approve"
---
Ask for one missing fact at a time. Confirm the interpreted objective when ambiguous. Request approval separately for a specific operation, target and revision. A clarification never grants permission. On denial, stop that operation. Discard stale answers and request a new review if the operation changes.
