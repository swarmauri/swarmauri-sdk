from swarmauri_executionrecords_default import (
    ExecutionCapabilities,
    ExecutionSnapshot,
    DriverStep,
)

item = ExecutionSnapshot("run", "task", "local")
assert ExecutionCapabilities().pause
step = DriverStep({"page": 2})
paused = item.revised(status="paused", state=step.state)
assert paused.state == {"page": 2}
assert item.status == "ready"
