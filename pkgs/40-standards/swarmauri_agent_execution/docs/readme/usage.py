import argparse
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import ExecutionAgent, WorkBinding
from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_decisionrecords_default import Decision
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)
from swarmauri_permission_default import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_skill_human_interaction import HumanInteractionSkill
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class ReleaseDriver(ExecutionDriverBase):
    """Build a preview and record a decision offline."""

    def supports(self):
        return ExecutionCapabilities()

    async def step(self, snapshot):
        state = snapshot.state
        if "preview" not in state:
            channel = state["answers"][0][1] if state["answers"] else "preview"
            return DriverStep(
                {**state, "preview": f"{channel} / {state['prompt']}"}
            )
        return DriverStep(state, completed=True, result=state["preview"])


def policy(view):
    if not view.answers:
        return Decision("clarify", question="Which release channel?")
    if len(view.answers) == 1:
        return Decision(
            "confirm",
            question=f"Prepare {view.objective} for {view.answers[0][1]}?",
        )
    return None


async def main(interactive=False, deny=False):
    with TemporaryDirectory() as folder:
        drivers = {"release": ReleaseDriver()}
        bindings = (
            WorkBinding(
                "preview",
                "release",
                Permission("prepare", "release", "studio"),
                approval=True,
            ),
        )
        store = SqliteTaskStore(path=Path(folder) / "tasks.db")
        controller = DefaultExecutionController(
            tasks=store,
            checkpoints=SqliteRunStore(path=Path(folder) / "runs.db"),
            drivers=drivers,
        )
        manager = DefaultTaskManager(store=store, executions=controller)
        agent = ExecutionAgent(
            manager=manager,
            controller=controller,
            store=store,
            subject="operator",
            tenant="studio",
            bindings=bindings,
            skills=(HumanInteractionSkill.from_default(),),
            provider=RuleDecisionProvider(rules=(policy,)),
        )
        task_id = agent.submit("Winter update")
        print("Task", task_id)
        progress = await agent.run(task_id)
        while progress.pending:
            pending = progress.pending
            question = pending.decision
            print(question.action, question.question)
            if question.action == "clarify":
                answer = input("Channel > ") if interactive else "beta"
            else:
                answer = (
                    input("Approve? [yes/no] > ").strip().lower() == "yes"
                    if interactive
                    else not (deny and question.action == "approve")
                )
            agent.respond(task_id, pending.interaction_id, answer)
            if question.action == "confirm" and answer:
                print("Operator pause", agent.pause(task_id).status)
                print("Operator resume", agent.resume(task_id).status)
            progress = await agent.run(task_id)
        for choice in progress.history:
            print("Decision", choice.action, choice.target)
        print("Results", progress.results)
        print(progress.status)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--deny", action="store_true")

    asyncio.run(main(**vars(parser.parse_args())))
