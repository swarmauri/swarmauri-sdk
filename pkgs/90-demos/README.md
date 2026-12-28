# Runnable SDK demos

Run these commands from the repository root. Each project has its own uv lockfile. The SDK workspace does not install or publish demos.

| Project | Command | What to expect |
| --- | --- | --- |
| [Http Ip Trust](swarmauri_demo_http_ip_trust/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_http_ip_trust demo-http-ip-trust` | Verify a loopback IP certificate, JWT and signed request and response over HTTPS. Use the bundled test secret only on loopback. |
| [Attenuating Delegation](swarmauri_demo_attenuating_delegation/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_attenuating_delegation demo-attenuating-delegation` | Exercise grant attenuation with ephemeral keys and SQLite stores. No model or network service is needed. |
| [Groq Skill Agent](swarmauri_demo_groq_skill_agent/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_groq_skill_agent demo-groq-skill-agent` | Run a local skill from a Groq tool call and verify its marker file. Set GROQ_API_KEY for a billable request. Run in an isolated environment because the skill executes local commands. |
| [Document Assistant](swarmauri_demo_document_assistant/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_document_assistant demo-document-assistant` | Read a document with an offline model and live JWT verification. The document and issuer are temporary. |
| [Delegated Research](swarmauri_demo_delegated_research/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_delegated_research demo-delegated-research` | Trace a coordinator delegating document retrieval to research agents. No API key is needed. |
| [Execution Agent](swarmauri_demo_execution_agent/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_execution_agent demo-execution-agent` | Preview a release through an execution driver and approval policy. Each run gets temporary SQLite state. |
| [Supervisor Agent](swarmauri_demo_supervisor_agent/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_supervisor_agent demo-supervisor-agent` | Route an order to packing or reservation based on stock. Each run gets temporary SQLite state. |
| [Layout Engine](swarmauri_demo_layout_engine/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_layout_engine demo-layout-engine simple` | Serve four layout applications from one local project. The CRUD dashboard uses disposable data. Bind only to loopback. |
| [Package Maintenance](swarmauri_demo_package_maintenance/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_package_maintenance demo-package-maintenance start` | Stream Docker checks and resume an approved package repair. Use Linux containers. |
| [Delegated Https Agents](swarmauri_demo_delegated_https_agents/) | `uv run --locked --directory pkgs/90-demos/swarmauri_demo_delegated_https_agents delegated-https-agents` | Run two agents, a broker, a document service and llama.cpp. Set LLAMA_SERVER and QWEN_GGUF. |

## Layout scenarios

Use `simple`, `events`, `crud` or `mpa` as the final argument. Each serves a loopback HTTP application.

## Delegation diagrams

[Seven-panel technical atlas](swarmauri_demo_delegated_https_agents/docs/infographics/delegation.pdf)
