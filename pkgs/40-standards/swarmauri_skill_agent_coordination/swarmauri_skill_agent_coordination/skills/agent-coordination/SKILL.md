---
name: agent-coordination
description: Coordinate task-bound agents using dependencies and observed results.
metadata:
  triggers: "coordinate, assign, worker, supervise"
---
Compare each available worker with the required operation. Start only assigned workers whose prerequisites have completed. Pass only the declared inputs. Review returned evidence before continuing. Pause dependent workers if evidence is incomplete and explain which dependency blocks them.
