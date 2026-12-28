# swarmauri_agent_skill

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_agent_skill</strong></p>
<p align="center">Skill-aware agent wrapper for Swarmauri.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_skill/"><img alt="pypi: swarmauri_agent_skill" src="https://img.shields.io/pypi/v/swarmauri_agent_skill?labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml"><img alt="Source version: 0.11.1" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.11.1&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_skill/"><img alt="Monthly PyPI downloads: swarmauri_agent_skill" src="https://img.shields.io/pypi/dm/swarmauri_agent_skill?labelColor=292421&amp;color=08704E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/README.md"><img alt="README hits: swarmauri_agent_skill" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_agent_skill/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

SkillAgent adds selected skill instructions and resources to a conversation before calling a configured language model.

### Why This Package

Import `SkillAgent` from `swarmauri_agent_skill` to compose your model and skills in one agent. The agent selects skills, adds their context to the conversation, and returns the model's reply. [SkillAgent implementation](swarmauri_agent_skill/SkillAgent.py)

### When to Use

Use `SkillAgent` when the same model needs different instructions for different tasks, such as drafting and reviewing release notes.

### Features

- Use one loaded skill automatically or select among multiple skills by name.
- Discover filesystem skills from metadata and load instructions when a skill is selected.
- Use `exec` or `aexec` and choose whether to keep conversation history between requests.
- Provide a skill execution tool to models that accept a toolkit.

### Non-Goals

`swarmauri_agent_skill` owns skill-aware agent wrapper for Swarmauri. Its imports do not by themselves configure credentials, deploy a service, or certify the behavior of its consumers. Dependencies and neighboring packages retain their own documented responsibilities.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`, `swarmauri-standard`, `swarmauri-tool-skill-execution`. Read the example’s inputs and service requirements before execution.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add swarmauri_agent_skill
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install swarmauri_agent_skill
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add swarmauri_agent_skill
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

From the package checkout, set `GROQ_API_KEY` in your environment. Run the script from this package's directory. The script sends the example prompt to Groq.

```bash
uv run --no-project --with swarmauri_agent_skill --with swarmauri_llm_groq python docs/readme/quick_start.py
```

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/docs/readme/quick_start.py).

```python
import os

from swarmauri_agent_skill import SkillAgent
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.skills.SkillBase import SkillBase


def create_agent(llm: LLMBase, skill: SkillBase) -> SkillAgent:
    return SkillAgent(llm=llm, skills=[skill], require_skill=True)


def main() -> None:
    from swarmauri_skill_local import LocalSkill
    from swarmauri_llm_groq import GroqToolModel

    llm = GroqToolModel(
        api_key=os.environ["GROQ_API_KEY"],
        name="openai/gpt-oss-20b",
    )
    skill = LocalSkill(
        name="release-summary",
        description="Summarize a release in one sentence.",
        instructions="Explain the user-facing change in one sentence.",
    )
    agent = create_agent(llm, skill)
    print(
        agent.exec("The SDK now supports loading skills from local folders.")
    )


if __name__ == "__main__":
    main()
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

Pass a configured LLM and a loaded skill to `create_agent`. It returns a `SkillAgent` that selects the single loaded skill when you call `agent.exec(prompt)`.

---

## Usage

### Common Workflows

To review a draft with filesystem skills, install `swarmauri_skill_local` alongside the quick-start dependencies. Create `skills/drafting/SKILL.md` and `skills/review/SKILL.md`. Each file needs YAML front matter with `name` and `description`, followed by the instructions. For example, use this content in `skills/review/SKILL.md`.

```markdown
---
name: review
description: Review a release note for clarity.
---
Identify unclear claims and suggest concise edits.
```

Use `name: drafting` with drafting instructions for the other skill. Save a draft to `draft.md`, then run the script. It loads both skill directories, explicitly selects the review skill, and prints the model's review.

```bash
uv run --no-project --with swarmauri_agent_skill --with swarmauri_llm_groq --with swarmauri_skill_local python docs/readme/usage.py skills/drafting skills/review draft.md
```

The [Groq example](../../90-demos/swarmauri_demo_groq_skill_agent/README.md) also demonstrates a model invoking the skill execution tool against a local skill script.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/docs/readme/usage.py).

```python
import argparse
import os
from pathlib import Path

from swarmauri_agent_skill import SkillAgent
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.skills.SkillBase import SkillBase


def review_draft(
    llm: LLMBase,
    drafting_skill: SkillBase,
    review_skill: SkillBase,
    draft: str,
):
    agent = SkillAgent(
        llm=llm,
        skills=[drafting_skill, review_skill],
        require_skill=True,
    )
    return agent.exec(
        f"Review this draft:\n{draft}",
        skill_names=[review_skill.name],
    )


def main() -> None:
    from swarmauri_llm_groq import GroqToolModel
    from swarmauri_skill_local import LocalSkill

    parser = argparse.ArgumentParser(
        description="Review a draft with SkillAgent."
    )
    parser.add_argument("drafting_skill", type=Path)
    parser.add_argument("review_skill", type=Path)
    parser.add_argument("draft", type=Path)
    args = parser.parse_args()

    llm = GroqToolModel(
        api_key=os.environ["GROQ_API_KEY"],
        name="openai/gpt-oss-20b",
    )
    print(
        review_draft(
            llm,
            LocalSkill.from_path(args.drafting_skill),
            LocalSkill.from_path(args.review_skill),
            args.draft.read_text(encoding="utf-8"),
        )
    )


if __name__ == "__main__":
    main()
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass a configured `LLMBase` implementation and loaded skills to `SkillAgent`. Use `turn_mode="single"` for isolated requests or `turn_mode="multi"` to keep conversation history. `aexec` processes multi-turn batches in order, even with `execution_mode="concurrent"`; only isolated single-turn batches run concurrently. Pass `skill_names` to `exec` or `aexec` to select specific skills. For lazy loading from directories, use `SkillAgent.from_skill_roots(llm, roots, LocalSkill)`.

### Error Handling

An unknown name in `skill_names` raises `ValueError`. With `require_skill=True`, a request that matches no skill also raises `ValueError`. Handle provider failures separately from skill selection failures.

### Best Practices

Use the explicit `swarmauri_agent_skill` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `SkillAgent`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

`swarmauri_agent_skill` is located in `standards` and owns skill-aware agent wrapper for Swarmauri. Source-declared APIs include `SkillAgent`. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml) records its direct dependency boundary.

### Public API and Import Surfaces

Import namespace: `swarmauri_agent_skill`.

Source-declared exports or types: `SkillAgent`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.agents` → `SkillAgent` → `swarmauri_agent_skill:SkillAgent`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The direct installation dependencies of `swarmauri_agent_skill` are `swarmauri-core`, `swarmauri-base`, `swarmauri-standard`, `swarmauri-tool-skill-execution`. These declarations do not imply automatic provider selection. Pass collaborators through the explicit constructors or call signatures in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py).

### Protocol Consumers

No direct package-manifest dependency on `swarmauri_agent_skill` was found in the audited three-repository inventory. External consumers may still use its documented imports or commands.

### Extensions

For `swarmauri_agent_skill`, use the source-declared public interfaces (`SkillAgent`) when composing or extending behavior. Its entry-point section below is authoritative for registered plugins; no additional extension loader is inferred from the package name.

---

## Operations and Readiness

### Operational Requirements

Operate `swarmauri_agent_skill` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swarmauri_agent_skill`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py). The `swarmauri_agent_skill` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swarmauri_agent_skill` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

Run `python -m pytest tests/unit/test_readme_sources.py` from the `swarmauri_agent_skill` package directory for the maintained example source checks (Python compilation and non-Python file presence). Behavioral tests may live in the repository’s shared suites; the new README syntax test is not presented as runtime coverage for skill-aware agent wrapper for Swarmauri.

The repository README gate also checks the required heading tree, metadata, managed fragments, and referenced files.

### Certification Status

No external certification is asserted for `swarmauri_agent_skill` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Why select this package?** `swarmauri_agent_skill` provides skill-aware agent wrapper for Swarmauri; use its own API boundary rather than assuming neighboring packages are bundled or configured automatically.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_agent_skill`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_agent_skill` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/swarmauri_agent_skill/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml) provide the supporting context for `swarmauri_agent_skill`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.
- [swarmauri_tool_skill_execution](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_skill_execution/README.md): Skill-aware subprocess execution tool for Swarmauri agents.
- [swarmauri_standard](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_standard/README.md): First-party Swarmauri standard components for agents, tools, parsers, vectors, model adapters, and composable intelligence workflows.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_agent_skill](https://pypi.org/project/swarmauri_agent_skill/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

This package is part of the Swarmauri SDK monorepo.

### Development Setup

Work from the `pkgs/40-standards/swarmauri_agent_skill` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_agent_skill` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_agent_skill` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_agent_skill` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_agent_skill` source version is `0.11.0`.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_skill/NOTICE) for attribution.
<!-- readme-standards:end notices -->
