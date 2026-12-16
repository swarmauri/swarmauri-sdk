# Running an execution agent and a supervisor

The execution agent advances one task at a time. Its decision provider sees eligible transitions and prior results. The supervisor adds task-bound workers and can select among drivers that the host has approved for each binding. Neither agent requires a tool-calling model.

## Try a release preview

From the repository root in PowerShell, use the checkout versions of core and base. This example includes its own local driver, SQLite stores and scripted operator responses.

```powershell
Set-Location pkgs
$execution = "40-standards/swarmauri_agent_execution"
uv run --package swarmauri_agent_execution --directory $execution python docs/readme/usage.py --interactive
```

Enter `stable` as the channel. Confirm the objective, then approve the two driver steps. Look for the pause and resume messages and the final result `stable / Winter update`. A negative reply stops the task. The example makes no external release.

## Watch the supervisor choose a worker

From the same `pkgs` directory, run

```powershell
$supervisor = "40-standards/swarmauri_agent_supervisor"
foreach ($stock in 8, 3, 1) {
    uv run --package swarmauri_agent_supervisor --directory $supervisor python docs/readme/usage.py --stock $stock
}
uv run --package swarmauri_agent_supervisor --directory $supervisor python docs/readme/usage.py --interactive
```

| Available units | Decision for a three-unit order | Expected result |
| --- | --- | --- |
| 8 | Start the packing agent | Three packed, five left |
| 3 | Start the reservation agent | Three held, zero left |
| 1 | Stop after checking inventory | Neither fulfillment agent runs |
| 8 with approval denied | Stop before advancing packing | Only inventory has a result |

The example chooses a driver after observing inventory. The controller only receives a driver name from the host's approved set. The receipt of a user reply and the next worker step are distinct operations.

## Integrate with an application

1. Authenticate the caller and authorize the objective, tenant, permissions and trusted drivers before constructing bindings. Keep task credentials out of model prompts.
2. Supply the same store and execution controller to the task manager and agent. List prerequisite bindings before dependent ones. Keep driver state and results JSON serializable.
3. Call `task_id = agent.submit(objective)` and `progress = await agent.run(task_id, max_steps=32)`. A bounded run can return an active task. Inspect the history before scheduling another run. Use `await agent.advance(task_id)` to progress one decision at a time.
4. Present `progress.pending` to an authenticated operator. Supply text for clarification and an explicit boolean for confirmation or approval. Call `agent.respond(task_id, pending.interaction_id, answer)` and then resume the run. A confirmation does not approve a driver step.
5. Use `agent.pause(task_id)`, `agent.resume(task_id)` or `agent.stop(task_id)` for operator intervention. Pauses are cooperative. An in-flight operation may finish. After a pause the agent requests a fresh step approval.
6. Retain the live agent for the lifetime of the task. SQLite stores execution checkpoints. Pending questions, worker assignments, ownership and decision history are process-local. An agent's completed status describes its plan. The underlying task manager maintains its own admission status.

The LLM adapters use an injected async function accepting a prompt and returning JSON text. Their runnable examples use scripted local completions. The rule provider never calls a remote model. Review worker results before sending them to any external provider. Worker assignments are application-level routing, not process isolation.

## Packages and runnable examples

- [ExecutionAgent](../../pkgs/40-standards/swarmauri_agent_execution/docs/readme/usage.py) — Coordinate bounded task decisions, checkpoints and human review.
- [SupervisorAgent](../../pkgs/40-standards/swarmauri_agent_supervisor/docs/readme/usage.py) — Assign task-scoped work to SDK agents and coordinate their results.
- [RuleDecisionProvider](../../pkgs/40-standards/swarmauri_decisionprovider_rule/docs/readme/usage.py) — Select task transitions with ordered rules and deterministic fallback.
- [LLMDecisionProvider](../../pkgs/40-standards/swarmauri_decisionprovider_llm/docs/readme/usage.py) — Resolve structured task decisions from an asynchronous model completion.
- [CompositeDecisionProvider](../../pkgs/40-standards/swarmauri_decisionprovider_composite/docs/readme/usage.py) — Consult decision providers in priority order until one proposes an action.
- [RuleIntentResolver](../../pkgs/40-standards/swarmauri_intentresolver_rule/docs/readme/usage.py) — Resolve exact user phrases to configured operations.
- [LLMIntentResolver](../../pkgs/40-standards/swarmauri_intentresolver_llm/docs/readme/usage.py) — Interpret user prompts as allowed operations or clarification questions.
- [IntentInvoker](../../pkgs/40-standards/swarmauri_invoker_intent/docs/readme/usage.py) — Route resolved prompts through an authorized invocation binding.
- [TaskManagementSkill](../../pkgs/40-standards/swarmauri_skill_task_management/docs/readme/usage.py) — Manage task admission, execution boundaries and lifecycle changes.
- [TaskDecompositionSkill](../../pkgs/40-standards/swarmauri_skill_task_decomposition/docs/readme/usage.py) — Break an objective into ordered units with observable completion criteria.
- [AgentCoordinationSkill](../../pkgs/40-standards/swarmauri_skill_agent_coordination/docs/readme/usage.py) — Coordinate task-bound agents using dependencies and observed results.
- [DelegationSkill](../../pkgs/40-standards/swarmauri_skill_delegation/docs/readme/usage.py) — Delegate bounded responsibility under an existing authorization grant.
- [ExecutionMonitoringSkill](../../pkgs/40-standards/swarmauri_skill_execution_monitoring/docs/readme/usage.py) — Observe checkpoint progress and surface actionable blockers.
- [HumanInteractionSkill](../../pkgs/40-standards/swarmauri_skill_human_interaction/docs/readme/usage.py) — Ask focused questions and separate user intent from permission to act.
- [ReplanningSkill](../../pkgs/40-standards/swarmauri_skill_replanning/docs/readme/usage.py) — Revise remaining work when inputs, outcomes or constraints change.
