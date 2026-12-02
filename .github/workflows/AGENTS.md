# GitHub Actions workflows

Workflows in this directory implement repeatable, reusable automation that applies across packages and deliveries. Keep repository, organization, and release operations parameterized by their supported inputs.

- Use established workflows for build, test, documentation validation, and publication. A workflow must serve a recurring repository-wide or cross-package need.
- Keep one-off migration checks, dated compatibility campaigns, individual packages, demos, and particular release waves out of workflow definitions. Pass the intended scope to an existing reusable workflow when it supports that scope. Keep historical release manifests and evidence with their releases.
- Keep workflow YAML focused on orchestration. Put assertions in the repository's tests and run the standard package or repository test commands from CI.
- Apply each quality gate once. Use the shared README standards workflow for repository documentation checks.
- Use the root index.toml as the package catalog for discovery and validation. Update its entries with the relevant package changes and validate its contract and coverage in the shared change validation flow.
- Preserve required status check names and publishing gates when editing shared workflows.
