# Typed decisions within the optimizer family

The integration baseline is 0fedd0ea3a. Keep IOptimizer.optimize(candidates, **constraints), OptimizerBase and IMultiObjectiveOptimizer unchanged. The additional IDecisionOptimizer[Request, Decision] interface gives workflows a typed decide(request) boundary. DecisionOptimizerBase retains the existing optimizer resource and accepts one request via optimize(request), optimize(candidates=request) or optimize(request=request). Unknown keywords or duplicate requests are errors. New algorithms implement decide. They must agree on both request and decision types to substitute for each other.

| Inspected family | Reuse | Gap and disposition |
|---|---|---|
| 10-interfaces/swarmauri_core/optimizers, IOptimizer and IMultiObjectiveOptimizer | Legacy calls and benefit-vector frontier | Add typed request and result separately. Preserve existing clients. |
| 20-bases/swarmauri_base/optimizers, OptimizerBase | Resource, identity and registration | Add a typed bridge with a single ComponentBase ancestor. No new namespace or provider entry point. |
| 40-standards/swarmauri_optimizer_pareto, ParetoOptimizer | Existing frontier algorithm | Does not specify population decisions. Keep intact as a regression control. |
| 40-standards/swarmauri_evolutionstrategy_monotonic, MonotonicEvolutionStrategy | Callback-driven evolution | Lifecycle and evaluation stay outside the decision interface. |

Subsequent phases integrated the providers and compatibility adapters. The SDK owns reusable decisions and operators. Brachylogy optimization owns prompts, benchmark panels and acceptance gates. Peagen can schedule work and persist the resulting decision.

Validation at this baseline used isolated Python 3.12 wheel installs. Core passed 192 tests and Pareto passed five. Base passed 844 in the full run with seven skips and one expected failure. The Windows junction test encountered sandbox permission denial and passed on its separate rerun. The existing master optimizer interface and base files have no diff.
