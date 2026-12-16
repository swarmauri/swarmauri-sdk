---
name: task-management
description: Manage task admission, execution boundaries and lifecycle changes.
metadata:
  triggers: "task, pause, resume, cancel, checkpoint"
---
Inspect the current task and execution IDs before proposing a change. Advance one ready execution at a time. Pause at a checkpoint when a dependency is unavailable. Resume only an active, authorized task after the condition clears. Report the last durable state and distinguish a stop request from a stopped execution.
