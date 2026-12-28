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

## Delegated HTTPS agents

[Run the full example](delegated_https_agents.py) with a TLS-enabled llama.cpp server binary and the Qwen3-1.7B Q8_0 GGUF. The host launches the model on loopback. Provide file paths to existing assets. The example does not download or publish data.

From the checkout root in PowerShell, replace the two example paths and run

```powershell
$env:QWEN_GGUF = 'D:\Models\Qwen3-1.7B-Q8_0.gguf'
$env:LLAMA_SERVER = 'D:\llama\llama-server.exe'
$env:UV_PROJECT_ENVIRONMENT = Join-Path $PWD '.tmp/delegation-wheel-demo'
uv sync --directory pkgs --python 3.12 --no-dev --no-editable --package swarmauri_workflow_documentassistant --package swarmauri_authoritystrategy_broker --package swarmauri_llm_llamacpp --package swarmauri_inference_chatcompletions --package swarmauri_schemaconverter_chatcompletions --package swarmauri_transport_asgi --package swarmauri_certs_x509 --package swarmauri_invoker_delegated
& "$env:UV_PROJECT_ENVIRONMENT/Scripts/python.exe" -I -u docs/examples/delegated_https_agents.py
```

The editor uses the compatibility adapter `DelegatedInvoker`. The reviewer uses `DefaultInvoker` directly. Both use the same dispatch checks. When migrating a custom strategy, explicitly declare `authority_kind` as `"delegated"` or `"workload"`. A missing or incompatible declaration denies dispatch before credential issuance. The endpoint independently checks credentials and live grant ancestry.

| Call | Transport | Authority |
| --- | --- | --- |
| Editor → reviewer → documents | HttpxClient → ASGITransport | mTLS, signed JWT and a live grant |
| Workloads → broker | HttpxClient → ASGITransport | Verified client certificate and broker policy |
| Agents → llama.cpp | HttpxClient → native model HTTPS API | Server certificate and distinct API keys |

The broker signs child credentials. The receiver obtains the TLS peer from the ASGI scope, checks the route and asks the broker to verify the token. The demo uses a local CA with URI names, a host-supplied user and a temporary SQLite store. Its processes share one OS account. Use a separate identity provisioning system and isolated secret storage in production.

The success trace includes two HTTP 200 responses and one read of `doc:123`. The example checks that anonymous connections, the wrong certificate, missing grants, access to `doc:456` and replay after revocation all fail. Tool arguments and answers are generated by the model, so a different model or template may fail these checks.

### Choosing an inference client

Both processes use the standard `ToolAgent` and `ToolLLM`. Each agent injects `LlamaCppModel` backed by its own `ChatCompletionsClient` and `ChatCompletionsSchemaConverter`, which wraps the JSON Schema from `ToolSchemaConverter`. Each model turn requires one validated call. The host callback selects the grant. A second request without tools summarizes the result.

`LlamaCppInferenceServer` launches the native executable, checks HTTPS readiness and stops the process on exit. Both classes ship in `swarmauri_llm_llamacpp`. The model can also connect to an independently managed endpoint. Qwen is the GGUF model selected by this example.
