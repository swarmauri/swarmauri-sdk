---
name: review-package
description: Review a Python package or Swarmauri SDK rollout for missing exports, integrations and test evidence.
---

# Review Package

For project requirements or a non-Python checkout, start with review_repository. Use review_package with sdk=false only when the remaining package policy fits the project. Use the following Swarmauri-specific discovery steps only for matching SDK conventions.

Request `brief=true` for a scoped repair. Use the [focused verification procedure](../../references/verify-brief.md) when a proposal is present. For explicitly required editable sources pass `editable` with their names or ["*"] for all local sources in the named consumer. Otherwise preserve existing editable settings.

Choose a focused review_scope request from the task. For legacy imports use `{"discover":".","focus":"migration","symbol":"Document"}`. For local uv repairs use `{"discover":".","focus":"dependencies","consumer":"pkgs/example/pyproject.toml"}`. Supply standalone=true only when the consumer is explicitly outside a workspace. Use require_public=true only for a rollout requiring all listed providers to be first-class. On route=confirm verify the cited matches using the focused procedure and stop when they answer the task. On route=inspect proceed with ordinary source inspection. Empty, ambiguous or incomplete coverage cannot certify a clean checkout. On route=review verify the suggested edits against the cited source and recheck after edits. Skip Review for unrelated work.

For an open-ended rollout, start with review_scope and request `{"discover":"."}` on the existing MCP session. Trace leads from authoritative contracts through exports, registries, consumers and assertions. Check for absent mappings, dynamic imports and untested behavior independently. Inspect omitted and unparsed counts. Reuse the session after edits and run relevant tests. No leads alone cannot establish readiness.

Use review_scope with base or packages, then review_package for each selected path. Read the [policy](../../references/review-policy.md). Include public expectations even if the manifest omits them. Inspect shared changes. Verify the registry, static export and installed import separately. Inspect validation reports independently before recommending release.

For release reviews set require_readme_check and require_tests to true. Supply reports only from the [trusted validation process](../../references/evidence.md). Record independent command results alongside any unknowns in the static verdict.

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
