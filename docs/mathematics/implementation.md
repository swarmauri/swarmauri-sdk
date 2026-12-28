# Mathematical measurements implementation

Local branch `feature/mathematical-contracts` starts at `a688502fb`, the retirement-layer branch. The [original proposal](sdk-refactor.md), [43-package matrix](sdk-43.csv) and [301 baseline targets](sdk-claims.csv) remain historical snapshots. Use the [model evidence table](model-evidence.csv) for current theorem names, domains and test paths.

The former swamauri-metric-wasserstein target now has two owners. The metric uses normalized empirical measures. The pseudometric maps raw observations to those measures and owns the derived similarity. The misspelled package remains an explicit-import adapter in layer 997. Release the metric first, then the pseudometric, then the adapter.

## Delivery by wave

| Wave | Implemented | Evidence and boundaries |
| --- | --- | --- |
| W0 | Snapshot of 43 mathematical packages and 17 general measurements | [Public surface](baseline.json) and regression tests. Entry points are compared against the snapshot. Historical serialized payloads and exception text are only partially covered. |
| W1 | Typed evaluation protocols in core, obligation sets, per-property interfaces, sample diagnostics and Lean pullback library | `supported_contracts` computes implications for one fixed domain and operation. Supplying sample results as proof is invalid. |
| W2 | Seven scalar, norm and edit providers, L1 support and a shared edit recurrence | Lean models include PiLp and minimum-length walks. Recurrence equivalence remains open. |
| W3 | Eight domain-specific metrics and five pseudometrics | Separate raw and quotient claims. Noninjective maps support weaker laws. See assumptions below. |
| W4 | Eleven similarities, corrections to Dice, Hellinger and Tanimoto, shared affinity and cosine operations | Signed Tanimoto remains supported with range −⅓ to 1. The unit-range contract applies to nonnegative inputs. Gzip symmetry requires symmetric cost. |
| W5 | Twelve legacy paths share operations with canonical providers. Five new distributions supply the missing owners. | Legacy imports remain usable. The [adapter comparisons](../../scripts/tests/test_mathematics_compatibility.py) test outputs and serialization. |
| W6 | Facade groups, manifests, test plugin integration, entry-point checks, distributions and isolated consumer tests | 323 model claims across 49 distributions, including 22 claims for the five new providers. No release or credential changes. |

## Compatibility and migration

| Existing distance suffix | Canonical provider | Conversion |
| --- | --- | --- |
| canberra | swarmauri-metric-canberra | Sum coordinate terms, with zero for each shared zero. |
| chebyshev | swarmauri-metric-supremum | Require matching dimensions. |
| chi-squared | swarmauri-semimetric-chi-squared | Use nonnegative coordinates and the one-half convention. |
| cosine | swarmauri-similarity-cosine | Use one minus the score. The old adapter retains its near-zero fallback and returns exact zero for equal nonzero vectors above that threshold. |
| euclidean | swarmauri-metric-euclidean | Use the L2 norm. |
| haversine | swarmauri-metric-haversine | Supply GeoPoint in latitude, longitude order with a 6,371,000 metre radius. Divide by 1,000 for legacy kilometres. |
| jaccard-index | swarmauri-metric-jaccard | Project values to sets. Two empty sets have zero distance. |
| levenshtein | swarmauri-metric-levenshtein | Round coordinates to Unicode code points. Different raw vectors can produce the same string. |
| manhattan | swarmauri-metric-lp | Choose p = 1. |
| minkowski | swarmauri-metric-lp | Use the configured positive integer p. |
| sorensen-dice | swarmauri-semimetric-sorensen-dice | Convert nonzero coordinates to support sets. |
| squared-euclidean | swarmauri-semimetric-squared-euclidean | Squared L2 fails the triangle inequality on 0, 1, 2. |

The new providers use version 0.1.0 locally. They accept explicit sets or equal-length vectors and return Cartesian matrices from `distances`. Existing APIs retain their own batch conventions. For the 17 measurement packages, `evaluate` coexists with existing state and calculation methods. Pattern matching takes keyword configuration. Mean evaluation reads the supplied values independently of the stored aggregate.

## Coordinate precision

The [December 15 review](https://github.com/swarmauri/swarmauri-sdk/pull/6455#discussion_r4926353828) identified a loss of separation at `n = 2**53`. Binary64 rounds `n + 1` to `n`. The shared distance operations now widen fixed-width integers to Python integers and subtract before rounding the difference. For mixed integer and float pairs at that boundary or above, subtraction uses the exact value of the supplied float. Lp keeps scalar and sequence integers through array construction.

| Canonical operation | Lean model | Expected distance between [n] and [n + 1] |
| --- | --- | --- |
| Euclidean, Lp, supremum | Real PiLp with p = 2, p ≥ 1, or p = ∞ | 1 |
| Squared Euclidean | Squared real L2 distance, with a triangle counterexample | 1 |
| Canberra | Sum of absolute differences divided by sums of magnitudes | 1 / (2n + 1) |
| Chi-squared | Half the sum of squared differences divided by coordinate sums on nonnegative histograms | 1 / (2(2n + 1)) |

The last two operations scale the difference and denominator separately to avoid overflowing coordinate sums. A shared zero contributes zero, matching division by zero in Lean. Python still rounds results. Squaring a difference of `1e-200` can underflow to zero, so the exact separation theorems do not establish separation for every Python input.

The compatibility tests cover these six providers and seven delegates, including both Manhattan and Minkowski. They exercise ordinary `Vector` validation. Integer and finite float coordinates survive Python and JSON construction. NumPy integer scalars are widened before validation. When numeric array promotion would round an integer, `to_numpy()` uses an object array. Operations such as SVD still round at their floating-point boundary. Inputs already rounded by callers cannot be recovered. The separate Lp matrix batch path uses NumPy arithmetic. Cosine and the Bhattacharyya and Hellinger affinities consume coordinates without subtracting them. Haversine, Jaccard, Levenshtein and Sørensen–Dice use separate operations.

## Evidence and open work

Lean checks exact models with their hypotheses. Compilation and the axiom allowlist check named theorems. The table records the corresponding model, without asserting a verified translation of Python. Explicit helper theorems also cover signed Tanimoto and triangle counterexamples. Remaining formal work includes the following.

- Relate floating-point Python, tolerances, numerical solvers and conversions to the exact operations. This includes WGS84, angular normalization, dynamic-programming recurrences and the Wasserstein sorted-CDF implementation.
- Establish domain-specific encodings where models use a general pullback, including sampled Sobolev functions, projections, common CDF grids and set indicators. Supply relation laws for callbacks and hold the sampling grid fixed.
- Check formula-specific correspondences for normalized probability vectors, complement scores and compressed byte lengths. No positive-semidefinite kernel certificate is inferred.
- Expand batch and serialized fixture coverage before removing any adapter. The clean wheel test used locally built SDK dependencies. It does not establish compatibility with every previously released dependency minimum.

## Initial validation before the 997 migration

- 69 isolated package unit suites on Python 3.12 yielded 1,623 passed, 86 skipped and one expected failure.
- 48 provider Lean checks and 48 wheel and sdist comparisons passed. The shared Lean library compiled separately. Run provider tests with the pinned toolchain, the Lean pytest plugin and `--require-lean`.
- 25 index, publication environment and catalog tests passed. README checks passed for all five new providers.
- A clean virtual environment installed 74 local SDK wheels, loaded all 65 target providers and their declared SDK entry points, and passed twelve adapter comparisons.

## Migration validation

A fresh environment installed 28 local wheels without swarmauri-standard. All twelve standalone compatibility imports loaded with no plugin entry points. Fourteen tests passed for the canonical conversions, serialization, zero cases and invalid inputs. The Lp metric and general Lp norm target 0.1.1 so the adapter can require support for p = 1. The historical baseline retains its original paths.

## Directed measurements

Import IQuasimetric from swarmauri_core.quasimetrics and QuasimetricBase from swarmauri_base.quasimetrics. Each implementation supplies distance(x, y). The base keeps batch order and checks the directed triangle inequality. A directed line with cost max(y − x, 2(x − y)) exercises asymmetric inputs in the base tests. No existing provider was reclassified as a quasimetric. IMetric, IPseudometric and IQuasimetric directly declare their respective obligation sets.

## Retirement gate

The approved retirement sequence still applies. All twelve published distance distributions now live in 997. Their explicit standalone imports remain available. The standard-kernel distance modules, legacy discovery group and facade aliases have been removed. The branch stages this migration before publication. Verify canonical releases before any final migration release. Before publication, assign release versions, raise the minimums for packages importing the new base and core APIs, rebuild the dependency graph, and verify released minimums. Preserve each historical name through its final migration release. Move to 999 only with public wheel and sdist evidence. Reserve 990 for superseded packages that have never shipped. Keep both Hellinger and the existing Wasserstein spelling until an explicit replacement decision.
