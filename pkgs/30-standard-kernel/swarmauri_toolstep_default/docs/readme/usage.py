from swarmauri_toolstep_default import (
    ProposedToolCall,
    ToolStep,
    ToolStepResult,
)

item = ProposedToolCall("call", "lookup", {"id": 1})
step = ToolStep([], [ProposedToolCall("call", "lookup", {"id": 1})])
result = ToolStepResult(ProposedToolCall("call", "lookup", {"id": 1}), "found")
assert step.calls == [item] and result.call == item
assert type(item)(**item.to_payload()) == item
