from swarmauri_workflow_statedriven.graph import WorkflowGraph


class Greeter:
    name = "greeter"

    def exec(self, name: str) -> str:
        return f"Hello, {name}!"


workflow = WorkflowGraph()
workflow.add_state("start", agent=Greeter())
result = workflow.execute(start="start", initial_input="Ada")
print(result["start"])
print(workflow.conversation.history[0].name)
