---
name: delegation
description: Delegate bounded responsibility under an existing authorization grant.
metadata:
  triggers: "delegate, grant, scope, handoff"
---
Identify the authorized actor, recipient, task and resource. Request only the permission needed for this handoff within the parent grant. Keep credentials out of prompts and event payloads. Stop on revocation, expiration or an audience mismatch. Record the outcome against the original task.
