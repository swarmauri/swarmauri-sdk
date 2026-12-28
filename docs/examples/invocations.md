# Choosing an invocation adapter

Each package implements [IInvoker](../../pkgs/10-interfaces/swarmauri_core/swarmauri_core/invocations/IInvoker.py). Call `await invoker.invoke(request, context)` and correlate the returned `InvocationResult.invocation_id` with the request. The caller chooses the adapter. Only the tool adapter requires a tool.

| Adapter | Choose it when | What result.value contains |
| --- | --- | --- |
| [DirectInvoker](../../pkgs/40-standards/swarmauri_invoker_direct/docs/readme/usage.py) | You already have a callable | Its return value, awaited if necessary |
| [ToolInvoker](../../pkgs/40-standards/swarmauri_invoker_tool/docs/readme/usage.py) | You need SDK tool execution policies | The executor outcome, including denial or failure status |
| [WorkflowInvoker](../../pkgs/40-standards/swarmauri_invoker_workflow/docs/readme/usage.py) | An ordered sequence maps each result to the next request | The final step value |
| [EventInvoker](../../pkgs/40-standards/swarmauri_invoker_event/docs/readme/usage.py) | A subscriber should process work independently | The publisher acknowledgement, which may be None |
| [TaskInvoker](../../pkgs/40-standards/swarmauri_invoker_task/docs/readme/usage.py) | A scheduler should advance the work later | An initial execution snapshot |
| [SessionInvoker](../../pkgs/40-standards/swarmauri_invoker_session/docs/readme/usage.py) | Several turns share a connection and state | The complete turn returned by the session |
| [DelegatedInvoker](../../pkgs/40-standards/swarmauri_invoker_delegated/docs/readme/usage.py) | A service must act under a narrowed grant | The verified service response value |

## Run the examples

From the checkout root, use the matching workspace sources for core, base and concrete packages. Some examples also use packages in their development group. On PowerShell run

```powershell
Set-Location pkgs
foreach ($kind in 'direct','tool','workflow','event','task','session','delegated') {
    $name = "swarmauri_invoker_$kind"
    uv run --package $name --directory "40-standards/$name" python docs/readme/usage.py
    if ($LASTEXITCODE) { throw "$name example failed" }
}
```

All examples run locally without hosted inference. The session example feeds local events into RealtimeAgent. The task example uses temporary SQLite stores. The delegated example uses the document assistant's demonstration issuer with ephemeral keys and exercises revocation.

## Bind an operation

The host authenticates the actor and admits a task. Build the context from that trusted state. Keep the request arguments separate from credentials. For a local edge, set `delegated=False` explicitly and supply the permitted caller, operation and exact permissions. Match the argument named `resource` to the requested permission. The local adapters enforce that binding and replace the parent execution ID with the host's value. They do not look up or validate grants.

For a delegated call, supply a configured DefaultInvoker with DelegatedAuthorityStrategy and an edge that requires delegation. Keep DefaultInvoker for services that intentionally support workload authority. An event subscriber needs its own trusted context.

## Plan for completion and retries

- A workflow awaits each step in order. Each mapper receives the original request and the previous value. A mapper handling a tool outcome should check its status before continuing. An exception stops execution without rolling back prior steps.
- An event returns after publication. Apply backpressure in the publisher and track downstream completion separately.
- A task starts an execution on an existing task. The host advances, pauses or resumes that execution by ID. Use a separate idempotency store if the same submission might arrive twice.
- Give each session its own adapter and task. The caller closes it with `await invoker.aclose()` in a finally block. For incremental events use the underlying realtime agent's streaming API.
- Use unique invocation IDs. Correlation alone does not prevent duplicate effects. A workflow derives deterministic child IDs from the outer ID and step position.
