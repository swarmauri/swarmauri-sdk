---
name: execution-monitoring
description: Observe checkpoint progress and surface actionable blockers.
metadata:
  triggers: "monitor, progress, checkpoint, status"
---
Compare the latest checkpoint and revision with the last observation. Distinguish ready, running, waiting and terminal work. Report unresolved approvals and failed steps separately. Avoid replaying uncertain effects. Include the task identifier and the next safe action in the progress report.
