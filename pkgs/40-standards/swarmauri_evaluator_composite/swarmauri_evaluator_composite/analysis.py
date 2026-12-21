"""Compare identified capabilities, retaining evidence and unknowns."""

from collections import defaultdict
from dataclasses import dataclass
from math import isfinite
from swarmauri_optimizer_reconciliation import ReconciliationOptimizer
from swarmauri_optimizer_pareto import ParetoOptimizer

from swarmauri_base.evaluators.CompositeEvaluatorBase import leaves
from swarmauri_core.evaluator_results import EvaluationResult
from swarmauri_base.measurements.binary import BinaryComparison
from swarmauri_metric_jaccard import JaccardMetric


@dataclass(frozen=True)
class Profile:
    """One revision. Binary coordinates refer to checks, not package scores."""

    report: EvaluationResult

    @classmethod
    def from_result(cls, result):
        profile = cls(result)
        profile.rows()
        return profile

    @property
    def identity(self):
        s = self.report.context.subject
        return (s.id, s.revision)

    def rows(self):
        rows = {}
        for row in leaves(self.report.children):
            key = row.criterion.id
            if key.startswith("gate:"):
                continue
            if key in rows or ":" not in key:
                raise ValueError("Expected unique dimension:capability keys")
            rows[key] = row
        if not rows:
            raise ValueError("No capability observations")
        return rows

    def cells(self):
        """Normalized pass indicators, excluding inapplicable criteria."""
        result = {}
        for key, row in self.rows().items():
            if row.outcome == "not_applicable":
                continue
            ev = row.observation.evidence
            known = (
                row.outcome in {"pass", "fail"}
                and ev.level in {"observed", "verified"}
                and ev.revision == self.identity[1]
                and ev.location.strip()
                and ev.method.strip()
            )
            result[key] = int(row.outcome == "pass") if known else None
        return result

    def vector(self):
        """Comparable quality fractions require complete observations."""
        groups = defaultdict(list)
        for key, value in self.cells().items():
            groups[key.split(":", 1)[0]].append(value)
        return {
            d: None if None in v else sum(v) / len(v)
            for d, v in sorted(groups.items())
        }

    def deficits(self):
        """Convert quality to fraction failing, preserving unknowns."""
        return {
            k: None if value is None else 1 - value
            for k, value in self.vector().items()
        }

    def actions(self):
        """Surface mandatory blockers before verification and advisory work."""
        priority = {"blocker": 0, "verify": 1, "advisory": 2}
        findings = [
            r.finding
            for r in leaves(self.report.children)
            if r.finding is not None
        ]
        return sorted(findings, key=lambda f: (priority[f.severity], f.key))

    def align(self, other):
        def signature(profile):
            c = profile.report.context
            return (
                c.subject.kind,
                c.scope,
                c.policy,
                c.versions,
                c.baseline_id,
                {
                    k: (r.criterion, r.outcome == "not_applicable")
                    for k, r in profile.rows().items()
                },
            )

        if signature(self) != signature(other):
            raise ValueError("Incompatible populations, policies or versions")

    def compare(self, after):
        """Measure observed pairs and preserve the denominator."""
        self.align(after)
        left, right = self.cells(), after.cells()
        known = {k for k in left if None not in (left[k], right[k])}
        a = {k for k in known if not left[k]}
        b = {k for k in known if not right[k]}
        result = dict(
            total=len(left),
            compared=len(known),
            unknown=set(left) - known,
            improved=a - b,
            regressed=b - a,
            persistent=a & b,
            union=a | b,
            changed=a ^ b,
            hamming=None,
            jaccard=None,
            euclidean=None,
            js_nats=None,
        )
        if known:
            binary = BinaryComparison(len(known), len(a ^ b))
            result.update(
                hamming=binary.mismatches,
                jaccard=JaccardMetric().distance(a, b),
                euclidean=binary.euclidean,
                js_nats=binary.js_nats,
            )
        return result

    def dominates(self, other, *, by_dimension=False):
        self.align(other)
        a, b = (
            (self.vector(), other.vector())
            if by_dimension
            else (self.cells(), other.cells())
        )
        return (
            bool(a)
            and None not in a.values()
            and None not in b.values()
            and (all(a[k] >= b[k] for k in a) and any(a[k] > b[k] for k in a))
        )


class Archive:
    """Keep comparable profiles and source references for candidate repairs."""

    def __init__(self, profiles=()):
        self._profiles = {}
        for p in profiles:
            self.add(p)

    def add(self, profile):
        if self._profiles:
            next(iter(self._profiles.values())).align(profile)
        if profile.identity in self._profiles:
            raise ValueError("Duplicate subject revision")
        profile.rows()
        self._profiles[profile.identity] = profile

    def matrix(self):
        return {k: p.cells() for k, p in self._profiles.items()}

    def frontier(self, *, by_dimension=False):
        complete = [
            p
            for p in self._profiles.values()
            if p.cells() and None not in p.cells().values()
        ]
        vectors = {}
        for p in complete:
            row = p.vector() if by_dimension else p.cells()
            vectors[p.identity] = [row[key] for key in sorted(row)]
        return [self._profiles[k] for k in ParetoOptimizer().optimize(vectors)]

    def rank(self, dimensions):
        """Lexicographic ranking of fully evaluated, ready candidates."""
        dimensions = tuple(dimensions)
        if not dimensions or len(set(dimensions)) != len(dimensions):
            raise ValueError("Expected distinct priority dimensions")
        values = {i: p.vector() for i, p in self._profiles.items()}
        if any(set(dimensions) - v.keys() for v in values.values()):
            raise ValueError("Missing priority dimension")
        eligible = [
            p
            for i, p in self._profiles.items()
            if p.report.verdict == "ready" and None not in values[i].values()
        ]
        return sorted(
            eligible,
            key=lambda p: (
                tuple(-values[p.identity][d] for d in dimensions),
                p.identity,
            ),
        )

    def bounds(self):
        """Best and worst observed capability states with strict unknowns."""
        rows = list(self.matrix().values())
        if not rows:
            raise ValueError("Empty population")
        best, worst = {}, {}
        for k in rows[0]:
            values = {p[k] for p in rows}
            best[k] = 1 if 1 in values else None if None in values else 0
            worst[k] = 0 if 0 in values else None if None in values else 1
        return best, worst

    def reconcile(self, target, *, costs=None):
        """Use weighted greedy cover with verified references."""
        if not self._profiles:
            raise ValueError("Empty population")
        next(iter(self._profiles.values())).align(target)
        costs = {} if costs is None else costs
        if costs.keys() - self._profiles.keys() or any(
            not isfinite(v) or v <= 0 for v in costs.values()
        ):
            raise ValueError("Expected positive costs for known revisions")
        cells = target.cells()
        refs = {
            k: p for k, p in self._profiles.items() if k != target.identity
        }
        plan = (
            ReconciliationOptimizer().optimize(
                {
                    i: {
                        k: None if v is None else bool(v)
                        for k, v in p.cells().items()
                    }
                    for i, p in refs.items()
                },
                target={
                    k: None if v is None else bool(v) for k, v in cells.items()
                },
                verified={
                    i: {
                        k
                        for k, r in p.rows().items()
                        if r.observation.evidence.level == "verified"
                    }
                    for i, p in refs.items()
                },
                costs={i: c for i, c in costs.items() if i in refs},
            )
            if cells
            else {"selected": [], "unresolved": set(), "verify": set()}
        )
        references = []
        for selected, covered in plan["selected"]:
            rows = refs[selected].rows()
            references.append(
                (
                    selected,
                    {k: rows[k].observation.evidence for k in sorted(covered)},
                )
            )
        return dict(
            references=references,
            unresolved=set(plan["unresolved"]),
            verify=plan["verify"],
        )


class Trajectory(Archive):
    """Ordered revisions of a single subject."""

    def add(self, profile):
        if (
            self._profiles
            and profile.identity[0] != next(iter(self._profiles))[0]
        ):
            raise ValueError("Different subjects")
        super().add(profile)

    def transitions(self):
        profiles = list(self._profiles.values())
        return [
            (a.identity, b.identity, a.compare(b))
            for a, b in zip(profiles, profiles[1:])
        ]
