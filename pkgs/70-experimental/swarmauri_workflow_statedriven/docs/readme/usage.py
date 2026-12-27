from swarmauri_workflow_statedriven.graph import WorkflowGraph


class Writer:
    def __init__(self) -> None:
        self.written: list[str] = []

    def exec(self, payload: str) -> None:
        self.written.append(payload)
        raise TimeoutError("No acknowledgement")


writer = Writer()
workflow = WorkflowGraph()
workflow.add_state("write", agent=writer)
try:
    workflow.execute(start="write", initial_input={"item": 42})
except TimeoutError:
    # The write completed. Reconcile it before considering a retry.
    print(writer.written)
