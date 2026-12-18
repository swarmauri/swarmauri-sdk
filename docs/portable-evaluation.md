# Portable evaluation and evolution

Use the local workspace versions of core and base together with these providers.
Each row links to a package guide with two executable examples. The module name
matches the distribution name in the first column. The examples require Python
3.11 through 3.15. The staging run used Python 3.13 on Windows.

## Selecting a strategy

For a finite candidate space, start with deterministic verification.
Use the cost-aware strategy when a measured proposal time and per-edit cost
are available. It searches at most one estimated proposal wave of edits
before requesting a proposal batch. This is a heuristic. Recalibrate the
timings for the target machine and task.

The following example uses a deterministic scorer and spends no model tokens.

```python
from swarmauri_evolutionstrategy_costaware import CostAwareEvolutionStrategy

checks = {
    "base": {"import": True, "fallback": False},
    "unsafe": {"import": False, "fallback": True},
    "fixed": {"import": True, "fallback": True},
}
result = CostAwareEvolutionStrategy().evolve(
    "base", checks["base"], checks.__getitem__,
    candidates=["unsafe", "fixed"], limit=2,
    check_seconds=0.005, wave_seconds=0.5,
)
assert result["selected"] == "fixed"
assert not result["requested"]
```

Pass finite candidate iterables with stable, hashable identities. The edit
limit counts distinct evaluations. Bound generator work and model tokens
separately. A callback is trusted application code. The generic strategies
cannot limit an arbitrary external provider's token use.

## Evidence and decisions

Keep criterion keys, scope, policy, subject and evidence revisions aligned.
Archive identities should include the relevant revision. Negative knowledge
requires a scope identifying the parent, test set and policy. The in-memory
archive exposes snapshots for caller-managed persistence.

The review tool returns a normalized root mean square deficiency alongside
the per-dimension quality vector. Lower values are better. Unknown evidence
makes the complete score unavailable. Thresholds and mandatory criteria
continue to control readiness. A reference can demonstrate a repair without
proving that a combined implementation works. Check the combined revision
with Wave.accept before advancing.

The benchmark scorer and archived strategy replay are documented in
[the benchmark guide](../tools/review_bench/README.md).

## Mathematical foundations

| Package | Provider | Purpose |
|---|---|---|
| [swarmauri_distribution_bernoulli](../pkgs/40-standards/swarmauri_distribution_bernoulli/README.md) | `BernoulliDistribution` | Represent two possible outcomes with a fixed probability of success. |
| [swarmauri_distribution_categorical](../pkgs/40-standards/swarmauri_distribution_categorical/README.md) | `CategoricalDistribution` | Look up probability mass by distinct category labels. |
| [swarmauri_distribution_empirical](../pkgs/40-standards/swarmauri_distribution_empirical/README.md) | `EmpiricalDistribution` | Estimate probability mass from repeated observations. |
| [swarmauri_distribution_mixture](../pkgs/40-standards/swarmauri_distribution_mixture/README.md) | `MixtureDistribution` | Combine finite distributions by label with normalized nonnegative weights. |
| [swarmauri_measurement_shannonentropy](../pkgs/40-standards/swarmauri_measurement_shannonentropy/README.md) | `ShannonEntropyMeasurement` | Calculate entropy of a probability vector in bits. |
| [swarmauri_measurement_conditionalentropy](../pkgs/40-standards/swarmauri_measurement_conditionalentropy/README.md) | `ConditionalEntropyMeasurement` | Calculate conditional entropy of rows given columns of a joint probability table in bits. |
| [swarmauri_measurement_informationgain](../pkgs/40-standards/swarmauri_measurement_informationgain/README.md) | `InformationGainMeasurement` | Calculate mutual information between rows and columns of a joint probability table in bits. |
| [swarmauri_divergence_jensen_shannon](../pkgs/40-standards/swarmauri_divergence_jensen_shannon/README.md) | `JensenShannonDivergence` | Measure Jensen-Shannon divergence in nats for aligned discrete probability vectors. |
| [swarmauri_metric_normalizedhamming](../pkgs/40-standards/swarmauri_metric_normalizedhamming/README.md) | `NormalizedHammingMetric` | Measure the fraction of differing coordinates in equal length sequences. |
| [swarmauri_metric_jensenshannon](../pkgs/40-standards/swarmauri_metric_jensenshannon/README.md) | `JensenShannonMetric` | Compare aligned probabilities with Jensen-Shannon distance in square root nats. |
| [swarmauri_similarity_simplematching](../pkgs/40-standards/swarmauri_similarity_simplematching/README.md) | `SimpleMatchingSimilarity` | Measure the fraction of matching coordinates. |
| [swarmauri_similarity_jensenshannon](../pkgs/40-standards/swarmauri_similarity_jensenshannon/README.md) | `JensenShannonSimilarity` | Compare aligned probabilities with Jensen-Shannon similarity. |
| [swarmauri_measurement_distancetoideal](../pkgs/40-standards/swarmauri_measurement_distancetoideal/README.md) | `DistanceToIdealMeasurement` | Measure distance to an explicit ideal using Euclidean distance or a supplied pairwise provider. |
| [swarmauri_measurement_normalizeddeficiency](../pkgs/40-standards/swarmauri_measurement_normalizeddeficiency/README.md) | `NormalizedDeficiencyMeasurement` | Calculate weighted root mean square distance from complete quality. |

## Benchmark statistics

| Package | Provider | Purpose |
|---|---|---|
| [swarmauri_measurement_confusionmatrix](../pkgs/40-standards/swarmauri_measurement_confusionmatrix/README.md) | `ConfusionMatrixMeasurement` | Count distinct positive labels and optional true negatives in a declared universe. |
| [swarmauri_measurement_precision](../pkgs/40-standards/swarmauri_measurement_precision/README.md) | `PrecisionMeasurement` | Measure the fraction of reported labels that are correct. |
| [swarmauri_measurement_recall](../pkgs/40-standards/swarmauri_measurement_recall/README.md) | `RecallMeasurement` | Measure the fraction of required labels identified. |
| [swarmauri_measurement_f1](../pkgs/40-standards/swarmauri_measurement_f1/README.md) | `F1Measurement` | Calculate the harmonic mean of precision and recall from counts. |
| [swarmauri_measurement_hitrateatk](../pkgs/40-standards/swarmauri_measurement_hitrateatk/README.md) | `HitRateAtKMeasurement` | Measure actionable cases with a relevant item among the first k recommendations. |
| [swarmauri_measurement_relativereduction](../pkgs/40-standards/swarmauri_measurement_relativereduction/README.md) | `RelativeReductionMeasurement` | Calculate fractional savings relative to a positive baseline. |
| [swarmauri_measurement_speedup](../pkgs/40-standards/swarmauri_measurement_speedup/README.md) | `SpeedupMeasurement` | Compare elapsed time against the original duration as a ratio. |
| [swarmauri_measurement_costperoutcome](../pkgs/40-standards/swarmauri_measurement_costperoutcome/README.md) | `CostPerOutcomeMeasurement` | Divide incurred cost by the number of successful outcomes. |
| [swarmauri_measurement_throughput](../pkgs/40-standards/swarmauri_measurement_throughput/README.md) | `ThroughputMeasurement` | Measure completed outcomes per unit of elapsed time. |

## Knowledge and convergence

| Package | Provider | Purpose |
|---|---|---|
| [swarmauri_knowledgearchive_capability](../pkgs/40-standards/swarmauri_knowledgearchive_capability/README.md) | `CapabilityKnowledgeArchive` | Track demonstrated capabilities and their source revisions. |
| [swarmauri_knowledgearchive_pareto](../pkgs/40-standards/swarmauri_knowledgearchive_pareto/README.md) | `ParetoKnowledgeArchive` | Identify nondominated revisions among complete observations. |
| [swarmauri_knowledgearchive_negative](../pkgs/40-standards/swarmauri_knowledgearchive_negative/README.md) | `NegativeKnowledgeArchive` | Record failed candidates under a fixed parent, policy and case digest. |
| [swarmauri_measurement_knowledgecompleteness](../pkgs/40-standards/swarmauri_measurement_knowledgecompleteness/README.md) | `KnowledgeCompletenessMeasurement` | Measure the share of criteria ever demonstrated in aligned history. |
| [swarmauri_measurement_knowledgegrowth](../pkgs/40-standards/swarmauri_measurement_knowledgegrowth/README.md) | `KnowledgeGrowthMeasurement` | Count newly demonstrated criteria in the latest revision. |
| [swarmauri_measurement_knowledgegap](../pkgs/40-standards/swarmauri_measurement_knowledgegap/README.md) | `KnowledgeGapMeasurement` | Count criteria disproved in every observed revision. |
| [swarmauri_measurement_reconciliationgap](../pkgs/40-standards/swarmauri_measurement_reconciliationgap/README.md) | `ReconciliationGapMeasurement` | Count current failures with a successful reference revision. |
| [swarmauri_measurement_preservation](../pkgs/40-standards/swarmauri_measurement_preservation/README.md) | `PreservationMeasurement` | Measure the share of prior successes retained after a change. |
| [swarmauri_measurement_regression](../pkgs/40-standards/swarmauri_measurement_regression/README.md) | `RegressionMeasurement` | Measure the share of prior successes lost after a change. |
| [swarmauri_measurement_improvement](../pkgs/40-standards/swarmauri_measurement_improvement/README.md) | `ImprovementMeasurement` | Measure the share of prior failures repaired by the latest change. |
| [swarmauri_evaluator_convergence](../pkgs/40-standards/swarmauri_evaluator_convergence/README.md) | `ConvergenceEvaluator` | Choose inspection, reconciliation, discovery or completion from aligned evidence. |
| [swarmauri_evaluator_discovery](../pkgs/40-standards/swarmauri_evaluator_discovery/README.md) | `DiscoveryEvaluator` | Identify persistent failures and features overrepresented in those failures. |
| [swarmauri_evaluator_preservation](../pkgs/40-standards/swarmauri_evaluator_preservation/README.md) | `PreservationEvaluator` | Accept strict gains only when all prior successes and required evidence survive. |

## Optimization

| Package | Provider | Purpose |
|---|---|---|
| [swarmauri_optimizer_pareto](../pkgs/40-standards/swarmauri_optimizer_pareto/README.md) | `ParetoOptimizer` | Select all nondominated alternatives from aligned finite benefit vectors. |
| [swarmauri_optimizer_weightedsetcover](../pkgs/40-standards/swarmauri_optimizer_weightedsetcover/README.md) | `WeightedSetCoverOptimizer` | Greedily select low cost references per newly covered requirement. |
| [swarmauri_optimizer_reconciliation](../pkgs/40-standards/swarmauri_optimizer_reconciliation/README.md) | `ReconciliationOptimizer` | Cover observed failures using only independently verified reference successes. |
| [swarmauri_optimizer_experimentwave](../pkgs/40-standards/swarmauri_optimizer_experimentwave/README.md) | `ExperimentWaveOptimizer` | Maximize distinct gains minus cost across compatible resource bounded experiments. |
| [swarmauri_optimizer_utility](../pkgs/40-standards/swarmauri_optimizer_utility/README.md) | `UtilityOptimizer` | Rank feasible actions by expected weighted benefit per unit of cost. |

## Search and evolution

| Package | Provider | Purpose |
|---|---|---|
| [swarmauri_searchstrategy_exhaustive](../pkgs/40-standards/swarmauri_searchstrategy_exhaustive/README.md) | `ExhaustiveSearchStrategy` | Visit each distinct hashable candidate once in input order. |
| [swarmauri_searchstrategy_bounded](../pkgs/40-standards/swarmauri_searchstrategy_bounded/README.md) | `BoundedSearchStrategy` | Limit candidate consumption even for an infinite input stream. |
| [swarmauri_searchstrategy_neighborhood](../pkgs/40-standards/swarmauri_searchstrategy_neighborhood/README.md) | `NeighborhoodSearchStrategy` | Order finite edits by minimum Hamming distance to aligned seeds. |
| [swarmauri_searchstrategy_grammar](../pkgs/40-standards/swarmauri_searchstrategy_grammar/README.md) | `GrammarSearchStrategy` | Enumerate a finite product of named grammar slots subject to a predicate. |
| [swarmauri_searchstrategy_negativeknowledge](../pkgs/40-standards/swarmauri_searchstrategy_negativeknowledge/README.md) | `NegativeKnowledgeSearchStrategy` | Skip disproven edits only in the matching archived evaluation context. |
| [swarmauri_searchstrategy_modelguided](../pkgs/40-standards/swarmauri_searchstrategy_modelguided/README.md) | `ModelGuidedSearchStrategy` | Request one bounded proposal batch and retain only legal distinct candidates. |
| [swarmauri_evolutionstrategy_monotonic](../pkgs/40-standards/swarmauri_evolutionstrategy_monotonic/README.md) | `MonotonicEvolutionStrategy` | Retain only candidates that gain at least one check without losing a pass. |
| [swarmauri_evolutionstrategy_deterministicfirst](../pkgs/40-standards/swarmauri_evolutionstrategy_deterministicfirst/README.md) | `DeterministicFirstEvolutionStrategy` | Search finite edits before requesting one optional batch of proposals and repairs. |
| [swarmauri_evolutionstrategy_costaware](../pkgs/40-standards/swarmauri_evolutionstrategy_costaware/README.md) | `CostAwareEvolutionStrategy` | Estimate a search prefix from warm inference time and cost per verification. |
| [swarmauri_evolutionstrategy_convergencefirst](../pkgs/40-standards/swarmauri_evolutionstrategy_convergencefirst/README.md) | `ConvergenceFirstEvolutionStrategy` | Combine historical evidence into one report before invoking a targeted proposal callback. |
