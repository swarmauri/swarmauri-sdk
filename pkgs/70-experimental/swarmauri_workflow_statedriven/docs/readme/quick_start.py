import json

from swarmauri_workflow_statedriven.graph import WorkflowGraph


class Greeter:
    def exec(self, payload: str) -> str:
        return f"Hello, {json.loads(payload)['name']}!"


workflow = WorkflowGraph()
workflow.add_state("start", agent=Greeter())
result = workflow.execute(start="start", initial_input={"name": "Ada"})
print(result["start"])
