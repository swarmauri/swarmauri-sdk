"""Exact, bounded selection of independent improvements for one iteration."""

from dataclasses import dataclass
from itertools import combinations
from math import comb

from .analysis import Profile

SESSION_LIMIT = 1000


def _integer(value, lower, upper=None):
    if (
        type(value) is not int
        or value < lower
        or (upper is not None and value > upper)
    ):
        raise ValueError("Invalid integer budget or weight")
    return value


@dataclass(frozen=True)
class Experiment:
    """A candidate evaluated against one baseline, with declared resources."""

    name: str
    baseline: tuple[str, str]
    profile: Profile
    writes: frozenset[str]
    reads: frozenset[str] = frozenset()
    tokens: int = 0
    cost: int = 0
    duration: int = 1

    def __post_init__(self):
        _integer(self.tokens, 0, SESSION_LIMIT)
        _integer(self.cost, 0)
        _integer(self.duration, 1)
        if not self.name.strip() or not self.writes:
            raise ValueError("Declare experiment name and affected resources")
        for names in (self.writes, self.reads):
            if not isinstance(names, frozenset) or any(
                not key.strip() for key in names
            ):
                raise ValueError("Use immutable canonical resource IDs")


@dataclass(frozen=True)
class Wave:
    baseline: Profile
    selected: tuple[Experiment, ...]
    gains: frozenset[str]
    net_value: int
    tokens: int

    def accept(self, combined: Profile):
        """Advance only after checking the actual combined revision."""
        if not self.selected:
            raise ValueError("No improvements selected")
        gains = _gains(self.baseline, combined)
        if gains is None or not self.gains <= gains:
            raise ValueError("Combined revision lost evidence or improvement")
        return combined


def _gains(base, candidate):
    base.align(candidate)
    if base.identity[0] != candidate.identity[0] or (
        base.identity == candidate.identity
    ):
        raise ValueError("Expected another revision of the same subject")
    old, new = base.cells(), candidate.cells()
    if None in new.values() or any(
        passed and not new[key] for key, passed in old.items()
    ):
        return None

    # Aggregate gates can fail despite the same leaf outcomes.
    def gates(profile):
        from swarmauri_base.evaluators.CompositeEvaluatorBase import leaves

        return {
            row.criterion.id: (row.criterion, row.outcome)
            for row in leaves(profile.report.children)
            if row.criterion.id.startswith("gate:")
        }

    before, after = gates(base), gates(candidate)
    if before.keys() != after.keys() or any(
        before[k][0] != after[k][0]
        or (before[k][1] == "pass" and after[k][1] != "pass")
        for k in before
    ):
        return None
    gained = frozenset(k for k in old if not old[k] and new[k])
    rows = candidate.rows()
    if any(rows[k].observation.evidence.level != "verified" for k in gained):
        return None
    return gained


def plan_wave(
    baseline: Profile,
    candidates,
    *,
    values: dict[str, int],
    workers: int,
    token_budget: int = 0,
) -> Wave:
    """Maximize value of distinct gains minus cost under hard constraints."""
    _integer(workers, 1)
    _integer(token_budget, 0)
    cells = baseline.cells()
    if None in cells.values() or values.keys() - cells.keys():
        raise ValueError("Require complete baseline and known value keys")
    for weight in values.values():
        _integer(weight, 0)
    eligible = []
    seen = set()
    for trial in sorted(candidates, key=lambda c: c.name):
        if trial.name in seen or trial.baseline != baseline.identity:
            raise ValueError("Duplicate name or stale baseline")
        seen.add(trial.name)
        if trial.tokens > token_budget:
            continue
        gain = _gains(baseline, trial.profile)
        if gain and sum(values.get(k, 0) for k in gain) > trial.cost:
            eligible.append((trial, gain))
    width = min(workers, len(eligible))
    # With independent gains and equal durations, the objective separates.
    if (
        width
        and all(t.tokens == 0 for t, _ in eligible)
        and len({t.duration for t, _ in eligible}) == 1
    ):
        touched = set()
        read = set()
        gains = set()
        for t, g in eligible:
            if t.writes & (touched | read) or t.reads & touched or gains & g:
                break
            touched.update(t.writes)
            read.update(t.reads)
            gains.update(g)
        else:

            def value(pair):
                trial, improved = pair
                return sum(values.get(k, 0) for k in improved) - trial.cost

            chosen = sorted(eligible, key=value, reverse=True)[:width]
            return Wave(
                baseline,
                tuple(t for t, _ in chosen),
                frozenset.union(*(g for _, g in chosen)),
                sum(map(value, chosen)),
                0,
            )
    if sum(comb(len(eligible), i) for i in range(1, width + 1)) > 250_000:
        raise ValueError("Exact search too large. Reduce the candidate set")
    best = Wave(baseline, (), frozenset(), 0, 0)
    rank = (0, 0, 0, 0)
    for count in range(1, width + 1):
        for group in combinations(eligible, count):
            trials = tuple(t for t, _ in group)
            tokens = sum(t.tokens for t in trials)
            if tokens > token_budget or any(
                a.writes & (b.writes | b.reads) or b.writes & a.reads
                for a, b in combinations(trials, 2)
            ):
                continue
            gained = frozenset.union(*(g for _, g in group))
            net = sum(values.get(k, 0) for k in gained) - sum(
                t.cost for t in trials
            )
            score = (net, -max(t.duration for t in trials), -tokens, -count)
            if score > rank:
                rank = score
                best = Wave(baseline, trials, gained, net, tokens)
    return best
