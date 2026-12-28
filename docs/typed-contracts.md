# Typed evaluation contracts

The [provider matrix](../tools/verification/typed_contracts.tsv) records the interface, method, distribution and class for each non-measurement binding. The [inventory test](../tools/verification/test_capability_inventory.py) checks the approved list independently of package discovery. Use Python 3.11–3.15 and matching SDK wheels from this branch. These packages are unreleased.

## Substitution rules

The arity classes are generic abstract classes. Implement the named contract through its SDK base. The original pairwise runtime check still recognizes objects offering evaluate and evaluate_many. Explicit inheritance is required for nominal static checks. Select the objective and units separately. For example, both recall and precision accept the same matrix, but a precision target cannot stand in for a recall target.

Binary coordinates are boolean tuples. A comparison takes two aligned inputs. A pairwise operation also computes a Cartesian matrix with one row per left operand. A missing observation stays unknown. Profile means omit unknowns and return None when all coordinates are unknown.

## Execution and admission

Paired, controlled, holdout and replay procedures live in Experiments. A controlled run compares the condition metadata supplied by the caller before and after each evaluation. Include the runtime, dataset revision and configuration in that metadata. A holdout callback runs once on the selected candidate. The check identifiers must be disjoint. The caller still owns the independence of the underlying cases.

Generation providers implement the Model contract. The two policy distributions implement Guardrail. Supply a TokenBudgetPolicy as token_policy on a text generation model and reuse one ledger path across all calls in a trial. Reservations count failures. Each ledger admits three calls with at most 600 framed input and 400 requested output tokens per call. This only covers calls through generate with that policy. The isolated worker retains its own ledger. Other model calls, direct backend calls and Codex orchestration are outside this policy.

NegativeKnowledgePolicy accepts a frozen set of rejected identities and a scope. Change the scope when the parent, test cases or policy changes. Pass the policy as the archive argument of NegativeKnowledgeSearchStrategy.

## Runnable examples

Each link runs against installed packages with no external model access. Run python followed by the linked path from the checkout root.

| Distribution | Example | Second example |
| --- | --- | --- |
| swarmauri_measurement_prevalence | [Quick start](../pkgs/40-standards/swarmauri_measurement_prevalence/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_prevalence/docs/readme/usage.py) |
| swarmauri_measurement_observationagreement | [Quick start](../pkgs/40-standards/swarmauri_measurement_observationagreement/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_observationagreement/docs/readme/usage.py) |
| swarmauri_measurement_profilemean | [Quick start](../pkgs/40-standards/swarmauri_measurement_profilemean/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_profilemean/docs/readme/usage.py) |
| swarmauri_measurement_disagreement | [Quick start](../pkgs/40-standards/swarmauri_measurement_disagreement/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_disagreement/docs/readme/usage.py) |
| swarmauri_measurement_setoverlap | [Quick start](../pkgs/40-standards/swarmauri_measurement_setoverlap/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_setoverlap/docs/readme/usage.py) |
| swarmauri_measurement_variation | [Quick start](../pkgs/40-standards/swarmauri_measurement_variation/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_variation/docs/readme/usage.py) |
| swarmauri_measurement_maxdeviation | [Quick start](../pkgs/40-standards/swarmauri_measurement_maxdeviation/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_maxdeviation/docs/readme/usage.py) |
| swarmauri_measurement_probabilityoverlap | [Quick start](../pkgs/40-standards/swarmauri_measurement_probabilityoverlap/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_measurement_probabilityoverlap/docs/readme/usage.py) |
| swarmauri_model_vocabulary | [Quick start](../pkgs/40-standards/swarmauri_model_vocabulary/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_model_vocabulary/docs/readme/usage.py) |
| swarmauri_evaluator_repository | [Quick start](../pkgs/40-standards/swarmauri_evaluator_repository/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_evaluator_repository/docs/readme/usage.py) |
| swarmauri_evaluator_candidate | [Quick start](../pkgs/40-standards/swarmauri_evaluator_candidate/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_evaluator_candidate/docs/readme/usage.py) |
| swarmauri_experiment_controlled | [Quick start](../pkgs/40-standards/swarmauri_experiment_controlled/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_experiment_controlled/docs/readme/usage.py) |
| swarmauri_experiment_holdout | [Quick start](../pkgs/40-standards/swarmauri_experiment_holdout/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_experiment_holdout/docs/readme/usage.py) |
| swarmauri_policy_tokenbudget | [Quick start](../pkgs/40-standards/swarmauri_policy_tokenbudget/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_policy_tokenbudget/docs/readme/usage.py) |
| swarmauri_policy_negativeknowledge | [Quick start](../pkgs/40-standards/swarmauri_policy_negativeknowledge/docs/readme/quick_start.py) | [Usage](../pkgs/40-standards/swarmauri_policy_negativeknowledge/docs/readme/usage.py) |

## Verification

Install all measurement wheels, the matrix providers, both plugin distributions, pytest and mypy. From the checkout root run

```sh
python tools/verification/typed_contracts.py
python tools/verification/typed_contracts.py --static
python -m pytest tools/verification/test_capability_inventory.py tools/verification/test_typed_contracts.py tools/verification/test_measurement_contracts.py
```

The static check validates source assignability and rejects a deliberately incompatible substitution. It does not type-check all provider internals. The runtime suite verifies installed method signatures and entry points, then exercises numerical identities and selection behavior.
