from swarmauri_base.processes import (
    ProcessEvent,
    ProcessHandle,
    ProcessOutput,
    ProcessRequest,
)

item = ProcessRequest(("echo", "ok"))
handle = ProcessHandle("job")
event = ProcessEvent(1, "stdout", b"ok")
output = ProcessOutput((ProcessEvent(1, "stdout", b"ok"),), 1)
assert output.events == (event,) and handle.id == "job"
assert type(item)(**item.to_payload()) == item
