# Evolution and assessment integration

The [provider inventory](packages.csv) lists current entry points. [Earlier component inventory](component-audit.csv) describes the input to the migration and retains old names. Read the [decision contract](DECISION_CONTRACT.md) for the boundary with the legacy optimizer API.

## Family decisions

Interface and base paths below are relative to swarmauri_core and swarmauri_base. Implementations live under pkgs/40-standards. Portable records live in swarmauri_values.evolution and the exchange envelope in swarmauri_specs.evolution. The SDK has no dependency on an experiment repository or task scheduler.

| Contract and base | Existing neighbor | Separate responsibility and variants |
|---|---|---|
| mutators/IMutator and MutatorBase | search_strategies | Apply one edit to an immutable program with parentage. Append and delete change the program in opposite ways. |
| mutation_strategies/IMutationStrategy and MutationStrategyBase | searchstrategy_exhaustive | Allocate edits to parents with seed, attempt and duplicate accounting. Uniform and failure-directed allocation use different evidence. |
| recombinators/IRecombinator and RecombinatorBase | IMutator | Require two distinct parents and preserve both identifiers. InstructionCrossover uses a cut while AlternatingCrossover interleaves aligned positions. |
| selectors/ISelector and SelectorBase | optimizers/IMultiObjectiveOptimizer | Select a bounded eligible subset under declared objectives. Elitist ranking and seeded tournament implement different policies. |
| archives/IArchive and ArchiveBase | knowledgearchive_pareto | Record numeric candidate membership over time. Elite and Pareto retention preserve different subsets. |
| analyzers/IAnalyzer and AnalyzerBase | evaluators/IEvaluator | Consume a scored study to describe population statistics, lineage and failures independently of subject verdicts. |
| analyzer_pools/IAnalyzerPool and AnalyzerPoolBase | evaluator_pools/IEvaluatorPool | Collect named study analyses without coercing them to check results. AnalyzerPool is sequential. ThreadedAnalyzerPool is for independent thread-safe analyzers. |
| termination_criteria/ITerminationCriterion and TerminationCriterionBase | guardrail_iteration | Test a generation progress record for budget, limit, convergence or stagnation. Do not infer statistical significance from an early stop. |
| evolution/IEvolutionEngine and EvolutionEngineBase | evolution_strategies/IEvolutionStrategy | Advance immutable state from validated answers. Generational and steady-state engines use different replacement schedules. |

Each family is registered through package entry points and the facade registries. Extend an existing family whenever the input, output and invariants match. The three historical evaluator-shaped optimizers delegate to direct helper APIs and retain the old entry point group. The master evidence router remains ConvergenceEvaluator. Use TrajectoryConvergenceEvaluator for numeric histories. Use the canonical JensenShannonMetric and JensenShannonDivergence with unit="bits" for legacy scores and the default nats for current consumers.

## Reproduce checks

Install the distributions listed in packages.csv with their dependencies and the facade. Run the commands from the SDK root in the installed wheel environment.

```sh
python docs/architecture/evolution/verify_registry.py
python docs/architecture/evolution/example.py
uv run --directory pkgs/40-standards/swarmauri_evolution_generational --isolated python -m pytest -v
```

Participating packages enable the swarmauri_tests_support.evolution pytest plugin and import their shared suites from its installed distribution. Cross-package dependencies are development-only. The [matrix](../../../pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/tests/evolution/matrix.py) swaps four decision policies, two engines and five mutation strategies. [Variant examples](../../../pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/tests/evolution/variants.py) exercise the two analyzer pools and two recombinators. Use a new run identity whenever model configuration, scoring policy, callbacks or dataset change. Preserve the feedback required by adaptive policies alongside the checkpoint. Work identities cover the experiment and task. Bind model-specific prompt digests separately when scheduling external inference.
