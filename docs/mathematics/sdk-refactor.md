# Swarmauri mathematical measurements • refactor plan

**Proposal, not a certification report.** Baseline [SDK master cfe1b833c](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs). Scope covers 43 distributions and their shared code. Five have Lean sources. No proof reruns or releases are represented here. Rows describe target contracts after corrections.

## Mandatory retirement for superseded distributions

Follow [PR #6453](https://github.com/swarmauri/swarmauri-sdk/pull/6453) and its [retirement rules](https://github.com/swarmauri/swarmauri-sdk/blob/a688502fbad7c05f0d746996bf09b67cdd7eca59/CONTRIBUTING.md#L214). The PR is open at planning time. Adopt its layout before moving packages. Reconcile any releases made before implementation. The original source links below identify the audit baseline.

Every replaced distribution leaves its active layer. This applies across all families. An in-place refactor with the same public identity stays active. Sharing a formula alone does not retire a distinct public contract.

- **990_deprecated_unpublished** holds superseded packages with no publication history. Remove workspace membership and block publication. Never create a publisher for retirement.
- **997_deprecated_pending_migration** holds published packages after the replacement is available and callers have migrated. Keep only for compatibility tests and one final migration release. Mark inactive, document the replacement, surface warnings, preserve old imports and serialized identities during transition. Exclude from routine release batches.
- **999_deprecated_dead** holds archived source and evidence after verifying the final migration release on PyPI. Record version, run, wheel and sdist hashes and replacement guidance. Remove workspace member and source entries, active registration and further release eligibility. Preserve historical PyPI releases.

### Wave 5 and 6 acceptance

All twelve legacy distance packages have prior publications. Cosine is staged in 997 by #6453. Reuse that move and verify its release status before dispatch. For the other eleven, publish and verify the canonical owner first. Test old and new paths including changed semantics, batch shape, ordering and exceptions. Migrate active callers and update index.toml, package paths, workspace sources, lockfile, documentation, facade and discovery together. Run scripts/tests/test_index_toml.py, scripts/tests/test_pypi_environment.py and affected package tests. Block 999 until registry evidence is recorded. Never republish a completed retirement.

The 43-row matrix names proposed owners and exact paths. Hellinger affinity is a proposed retirement if replaced by the coefficient package after API parity. The misspelled Wasserstein package follows the same route if a new distribution is approved. Do not rename either silently. Canonical owners inherit the formula proof obligations. Legacy adapters retain conversion and compatibility obligations, with archived proof evidence preserved. A final migration notice must distinguish old behavior from corrected mathematics.

## Decision and boundaries

Keep one canonical implementation per formula and mathematical domain. Reserve distance for a metric on the declared domain. A legacy name can remain importable during migration without granting metric status. Give every operation a domain, a result type, parameters, equality, formula and evidence. Separate a raw representation from its normalized image. Derive the strongest supported classification from the proven properties instead of checking a class name. Do not create every possible combination as a package.

## Delivery sequence

1. **Baseline and contracts.** Freeze the public surface including aliases, entry points, type identifiers, serialized payloads, batch results, units and exceptions. Capture known failures as regression tests with independent expected values. In parallel, build the Lean contract library and the Python interfaces below. Use absolute value, the zero pseudometric and Jaccard similarity as vertical pilots within their respective waves. Require all three to pass the complete proof and packaging path before scaling.
2. **Scalar, norm and edit metrics.** Seven packages. Start with Lp, supremum, absolute and discrete. Derive L2 and Frobenius through shared lemmas. Prove the edit recurrence separately. Keep small dependencies small.
3. **Domains and pullbacks.** Eight remaining metrics and five pseudometrics. Establish canonical types for directions, points, traces, point sets and empirical distributions. Verify ground metric requirements. Make configuration-dependent and overloaded cases separate claims. Check existing proofs before changing them.
4. **Similarities.** Eleven packages. Separate raw scores from their complements. Fix hardcoded answers first. Share angular, root-vector and set computations. Review signed Tanimoto compatibility and define a migration for empty and zero inputs. No unrelated divergence packages.
5. **Distance consolidation.** Twelve legacy packages. Work in the underlying swarmauri_standard implementations as well as the standalone wrappers. Migrate consumers and facade discovery before retirement. Independent work may proceed once a row's prerequisites pass.
6. **Release and retirement.** Recompute the package DAG from manifests after changes. Publish shared dependencies before affected providers and consumers. Test wheels outside the workspace against released minimums. Preserve old imports for a documented migration window. Gate removal on a reverse-dependency scan, clean registration and deserialization tests, and published replacements. Review the v0.12.0 deprecation notices explicitly. Keep prior PyPI files intact and roll forward with a patch if necessary. No automatic rename of swamauri-metric-wasserstein or mass republication.

## Python ownership and compatibility

- **10-interfaces / swarmauri_core.** Keep IMeasurement's existing value-retrieval contract compatible. Introduce a common generic measurement concept and typed evaluation protocols for nullary, unary and binary inputs. Pairwise specializes binary to two operands from the same domain. Keep the result generic until a numerical family specifies it. Do not override an arbitrary keyword call with a narrower positional signature. Defer additional arities until required.
- **17 existing measurement packages, separate compatibility track.** Nullary reads cover Static, FirstImpression and Zero. Unary operations cover Completeness, Distinctiveness, Maximum, MaximumLength, Mean, Minimum, MinimumLength, Missingness, PatternMatching, Sum, Uniqueness and TokenCountEstimator. Treat the two columns for RatioOfSums and the features and target for MutualInformation as logical binary inputs. Retain dataframe adapters, state, aggregation, thresholds and calculation methods. Test call, __call__ and calculate separately. No blanket migration or theorem claims for these 17 in the 43-package count.
- **Axiom interfaces.** Define INonNegative, IZeroDiagonal, ISeparating, ISymmetric, ITriangleInequality, IUnitDiagonal, IUnitSeparating and IBounded. Qualify each by operation, equality and domain. A bound includes endpoints. Keep positive semidefiniteness separate from separation. Runtime sample checks are diagnostics. Use a claim registry linked to named theorems, not empty structural protocols as proof.
- **20-bases / swarmauri_base.** Retain current resource identifiers, add new ones only where required, provide batched evaluation, domain validators, conversions and evidence lookup. A metric can satisfy several weaker contracts without inheriting from all of them. No concrete provider imports here.
- **30-standard-kernel, 40-standards and 50-community.** Pick a dependency-safe canonical owner. If swarmauri_standard cannot import a higher-layer provider, extract a small lower-level pure function used by both, or move the adapter up. Never create a reverse import cycle. Keep the old package as a thin adapter. Normalize coordinates, units, shapes and input identity explicitly. Test each adapter against its owner and intended historic behavior.
- **80-facades.** Check interface_registry.py, plugin_citizenship_registry.py, component registration, package entry points and old serialized names. Require one canonical discovery result per operation. Old explicit imports must still resolve. Document behavior corrections in migration notes.
- **95-tests.** Extend swarmauri_tests_lean_proof with shared definitions, theorem checking and artifact assertions. Keep Lean, Lake and Mathlib out of runtime dependencies. Keep package-specific proofs in the provider distribution. Follow index.toml catalog selection and flag missing or orphaned rows.

## Proof specification

Write a small machine-readable claims file per owner. Each entry records the public symbol, operation, domain and equality, parameter restrictions, mathematical definition, theorem names, counterexamples, numerical policy, corresponding tests and evidence status. For adapters include the canonical owner and the theorem connecting their conversion and result to that owner. Treat runtime callbacks as conditional on explicit hypotheses. Never certify arbitrary callbacks by sampling.

| Code | Target operation | Required mathematical properties |
|---|---|---|
| M | Metric | Nonnegative, zero diagonal, separation, symmetry, triangle |
| P | Pseudometric | Nonnegative, zero diagonal, symmetry, triangle |
| Q | Quasimetric | Nonnegative, zero diagonal, separation, triangle |
| D | Semimetric | Nonnegative, zero diagonal, separation, symmetry |
| U | Pseudosemimetric | Nonnegative, zero diagonal, symmetry |
| B | Bounded similarity | Range [0,1], unit diagonal, symmetry where specified |
| S | Separating similarity | B plus score one implies equality |
| C | Signed cosine | Range [-1,1], unit diagonal, symmetry |

Use the stated conventions consistently. A strict divergence requires nonnegativity, zero diagonal and separation. No new standalone quasimetric or divergence implementation is implied. Combined codes refer to distinct operations or domains as explained in each row. A missing axiom means unclaimed. A claim that an axiom fails requires a counterexample.

### Lean and Python acceptance

1. Establish shared Lean predicates and reusable lemmas for norm-induced metrics, injective embeddings, pullbacks, quotients, positive scaling, sums, score complements and monotone similarity transforms. Namespace each package. An aggregate theorem is acceptable if all required fields are projected and audited against the intended definition. For example, split an existing zero-iff-equal proof into zero diagonal and separation.
2. Place proof sources in each package's proofs directory and assertions in tests/proofs/test_lean_proof.py. Keep the pinned toolchain. Require named theorem type checks as well as #print axioms for each claim. Reject sorryAx, undeclared assumptions and missing audits. Preserve the plugin's standard allowlist. Verify imports in a clean extracted distribution. A wrapper may reuse a pinned proof with a local equivalence lemma.
3. Prove failed properties by explicit witnesses wherever a negative classification is claimed. Use exact rationals and finite sets where possible. For compressor behavior, validate concrete size certificates against the pinned runtime and keep unconditional claims limited to the wrapper mathematics. Track unknown properties separately.
4. Distinguish mathematical proof, algorithm equivalence, and executable conformance. Compare optimized algorithms with independent reference implementations. Cover degenerate inputs, batch parity, mixed representations, overflow, invalid parameters and zero denominators. Document error bounds and tolerances per numerical path. A theorem about an ideal geodesic does not verify Python's iterative solver. Withhold implementation-level certification without a verified refinement or error theorem.
5. In CI, select changed packages and reverse dependents of shared proof modules. Run the full matrix on shared contract changes and before release. Fail for a missing claim, mismatched theorem statement, absent packaged source, unreviewed behavior change or circular dependency. Validate wheel and sdist contents and rerun tests against clean installs. Keep assertions in tests and invoke them through existing CI mechanisms.
6. For each row, track baseline, specified, model proved, algorithm linked, Python tested, packaged and released separately. Preserve an explicit blocked state when evidence is incomplete. No skipped proof counts as passing.

## Package matrix


### Wave 2

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-metric-absolutevalue](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_absolutevalue) | Real scalars | M | **Absolute difference**. Prove via real norm. Reject nonfinite values and test sign reversal. |
| [swarmauri-metric-discrete](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_discrete) | Values with lawful equality | M | **Discrete 0/1**. Split on equality. Exclude NaN and nonreflexive values. |
| [swarmauri-metric-euclidean](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_euclidean) | Fixed dimension real vectors | M | **L2 specialization**. Prove equivalence to Lp with p=2. Compare sequences and vector paths. |
| [swarmauri-metric-frobenius](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_frobenius) | Fixed shape real matrices | M | **L2 on flattened matrix**. Prove flattening is injective and norm preserving. Prevent integer overflow and reject complex inputs. |
| [swarmauri-metric-levenshtein](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_levenshtein) | Strings of Unicode code points | M | **Unit edit cost**. Show dynamic program equals minimum edit cost. Use inverse edits and concatenation. Test empty strings. |
| [swarmauri-metric-lp](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_lp) | Fixed dimension real vectors, finite p ≥ 1 | M | **Lp family**. Use Minkowski inequality. Extend to p=1. Reject invalid p. Route infinity to supremum. |

### Wave 3

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-metric-sobolev](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_sobolev) | Equal length real vectors OR fixed linear samples and derivatives of functions | M + P | **Split vector and sampled modes**. Require positive zeroth weight for vector M. Prove sampled P via fixed feature map. Reject inconsistent derivative paths. No continuous Sobolev claim. |

### Wave 2

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-metric-supremum](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_supremum) | Fixed dimension real vectors | M | **Maximum absolute difference**. Prove max norm laws and equality to Chebyshev. Reject unequal lengths before zip. |

### Wave 3

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-metric-angular](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_angular) | Exact unit vectors of equal dimension | M | **Angular arc**. Reuse unit sphere proof. Show atan2 formula equivalence. Normalize or reject near-unit inputs. Test antipodes. |
| [swarmauri-metric-discrete-frechet](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_discrete_frechet) | Nonempty traces with metric ground, then quotient by consecutive repetitions | P + M | **Discrete Fréchet**. Reuse coupling and quotient lemmas. Prove recurrence correspondence. Compare [a] with [a,a]. |
| [swarmauri-metric-hamming](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/50-community/swarmauri_metric_hamming) | Normalized sequences of equal length, raw inputs with fixed normalization | M + P | **Mismatch count**. Prove coordinate sum and pullback. Test dictionaries with equal values and distinct keys. |
| [swarmauri-metric-hausdorff](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_hausdorff) | Finite nonempty sets with metric ground, then raw lists | M + P | **Hausdorff**. Reuse finite max-min proof. Test order and duplicate invariance and reject empty inputs. |
| [swarmauri-metric-haversine](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_haversine) | Canonical points on sphere, fixed positive radius | M | **Spherical geodesic**. Reuse sphere proof. Relate coordinates and formula. Check poles, dateline, antipodes and units. |
| [swarmauri-metric-wgs84](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_metric_wgs84) | Canonical points on WGS84 ellipsoid | M | **Intrinsic geodesic**. Reuse surface path proof. Separately bound solver error against independent references including near antipodes. Keep exact solver claim withheld. |
| [swamauri-metric-wasserstein](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swamauri_metric_wasserstein) | Finite empirical probability measures on real line, raw samples | M + P + B | **Wasserstein 1**. Prove sorted CDF area formula and measure separation. Test permutation, uniform replication and ties. Preserve swamauri identity pending rename decision. |
| [swarmauri-pseudometric-equivalencerelation](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_pseudometric_equivalencerelation) | Values with a proved equivalence relation | P | **Discrete quotient pullback**. Require relation laws for certification. Arbitrary callbacks remain unverified. Test nontransitive predicate. |
| [swarmauri-pseudometric-functiondifference](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_pseudometric_functiondifference) | Functions sampled on same fixed grid | P | **Evaluation pullback**. Prove L1, L2 and max cases. Freeze sample grid. Test functions agreeing only on grid. |
| [swarmauri-pseudometric-lp](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_pseudometric_lp) | Fixed projection or fixed sampling and p ≥ 1 | P + M | **Lp pullback**. Prove P for projection, M only for injective maps. Test omitted coordinates, shapes and scaling. |
| [swarmauri-pseudometric-projectionpseudometricr2](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_pseudometric_projectionpseudometricr2) | Real plane with one fixed axis | P | **Coordinate pullback**. Prove axis projection. Exhibit two points differing only in omitted component. |
| [swarmauri-pseudometric-zero](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_pseudometric_zero) | Any inhabited domain | P | **Constant zero**. Prove by reduction. Exhibit separation failure on two distinct points. |

### Wave 4

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-similarity-bhattacharyyacoefficient](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_bhattacharyyacoefficient) | Aligned finite probability distributions | S + D | **Root-vector inner product**. Prove square-root embedding and 1-s equals half squared chord length. Validate normalization and missing keys. |
| [swarmauri-similarity-braycurtis](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_braycurtis) | Nonnegative equal shape arrays including zero | S + D | **Bray–Curtis**. Prove 0/0 convention and separation. Refute triangle with (1,0),(1,1),(0,1). Prove total variation only on simplex if exposed. |
| [swarmauri-similarity-cosine](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_cosine) | Nonzero real vectors of fixed dimension | C + U | **Normalized dot product**. Prove signed bounds and scale invariance. Refute triangle with 0,60,120 degree directions. Exclude zero. |
| [swarmauri-similarity-dice](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_dice) | Finite multisets of nonnegative counts | S + D | **Sørensen–Dice**. Replace special cases with twice shared count over total mass. Prove empty convention. Test repeated tokens and abc versus bcd. |
| [swarmauri-similarity-gaussianrbf](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_gaussianrbf) | Real vectors and fixed positive gamma | S + D | **Gaussian RBF**. Prove via exp monotonicity. Prove PSD separately before any kernel certification. Test small collinear steps. |
| [swarmauri-similarity-gzip](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_gzip) | Canonical bytes, fixed compressor and level | B | **Clipped compression score**. Prove clipping and identity branch. Prove symmetry only in symmetric mode by min. Test a, aaaa, aaa. Raw NCD has separate contract. |
| [swarmauri-similarity-hellingeraffinity](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_hellingeraffinity) | Aligned finite probability distributions | S + D | **Delegate to Bhattacharyya**. Remove hardcoded 0.86. Prove equality to coefficient and test swapped (0.3,0.7) distributions. |
| [swarmauri-similarity-jaccardindex](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_jaccardindex) | Finite sets including empty | S + M | **Jaccard**. Prove cardinality ratio, empty convention and triangle for 1-s. Exhaust small finite universes. |
| [swarmauri-similarity-overlapcoefficient](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_overlapcoefficient) | Nonempty finite sets | B + U | **Overlap coefficient**. Prove containment gives one and symmetry. Use {a},{a,b},{b} to refute separation and triangle. |
| [swarmauri-similarity-tanimoto](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_tanimoto) | Nonzero nonnegative real vectors, proposed domain | S + D | **Dot product over squared norms minus dot product**. Remove proportional shortcut. Prove positive denominator, bounds and separation. Compare x and 2x. Decide signed-input compatibility first. |
| [swarmauri-similarity-trianglecosine](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_similarity_trianglecosine) | Nonzero real vectors, then unit directions | B + P + M | **Angular similarity**. Prove 1-s equals angle divided by pi. Raw P and unit M. Test positive rescaling. |

### Wave 5

| Package | Domain | Target | Operation and acceptance test |
|---|---|---|---|
| [swarmauri-distance-canberra](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_canberra) | Equal length real vectors | M + S | **Corrected Canberra**. Prove scalar triangle including per-coordinate 0/0=0, then sum. Test (0,1) versus (0,2) gives 1/3. Prove exp similarity. |
| [swarmauri-distance-chebyshev](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_chebyshev) | Fixed dimension real vectors | M + S | **Supremum**. Prove equality to maximum norm. Fail unequal lengths. Prove reciprocal similarity. |
| [swarmauri-distance-chi-squared](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_chi_squared) | Equal length nonnegative vectors | D + S | **Symmetric chi-squared**. Prove half-scaled formula and zero convention. Reject negative inputs. Refute triangle on 0,1,2. Prove reciprocal similarity. |
| [swarmauri-distance-cosine](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_cosine) | Nonzero real vectors | U + C | **Cosine similarity complement**. Prove 1-s adapter. Replace zero fallback with documented error in new API. Unit-domain D only. |
| [swarmauri-distance-euclidean](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_euclidean) | Fixed dimension real vectors | M + S | **Euclidean**. Prove adapter equivalence and reciprocal similarity. Test batch parity. |
| [swarmauri-distance-haversine](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_haversine) | Canonical spherical points | M + P | **Haversine**. Preserve 6371 km radius and coordinate order. Prove unit conversion and canonicalization. Raw aliases only P. |
| [swarmauri-distance-jaccard-index](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_jaccard_index) | Finite sets, then vectors projected to sets | M + P + B | **Jaccard complement**. Prove raw pullback and s=1-d. Fix empty pair to zero distance. Test reordered vectors. |
| [swarmauri-distance-levenshtein](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_levenshtein) | Vectors rounding to valid Unicode code points | P + B | **Levenshtein after conversion**. Prove pullback. Test rounding collisions. Define empty-pair normalized similarity and prove its range. |
| [swarmauri-distance-manhattan](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_manhattan) | Fixed dimension real vectors | M | **Lp at p=1**. Prove L1 adapter equality. Test mismatched dimensions. |
| [swarmauri-distance-minkowski](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_minkowski) | Fixed dimension real vectors and positive integer p | M + S | **Lp**. Prove adapter equality and reciprocal similarity separately. Reject p below one. |
| [swarmauri-distance-sorensen-dice](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_sorensen_dice) | Binary supports, then projected numeric vectors | D + U | **Dice complement on support sets**. Extract actual vector values. Define empty pair. Prove support projection. Refute separation on scaled vectors. |
| [swarmauri-distance-squared-euclidean](https://github.com/swarmauri/swarmauri-sdk/tree/cfe1b833cbcf0b9e093d52009e153a9727258537/pkgs/40-standards/swarmauri_distance_squared_euclidean) | Fixed dimension real vectors | D | **Squared L2**. Prove equality to squared Euclidean metric. Refute triangle with 0,1,2. |
