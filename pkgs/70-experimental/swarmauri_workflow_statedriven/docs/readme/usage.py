from swarmauri_workflow_statedriven.graph import WorkflowGraph


class WordCount:
    name = "word counter"

    def call(self, text: str) -> dict[str, int]:
        return {"words": len(text.split())}


workflow = WorkflowGraph()
workflow.add_state("count", tool=WordCount())
for line in ("one two", "three"):
    workflow.execute(start="count", initial_input=line)

for message in workflow.conversation.history:
    print(message.name, message.content)
workflow.conversation.clear_history()
