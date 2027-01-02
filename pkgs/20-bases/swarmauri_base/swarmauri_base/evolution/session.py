"""Pure step boundaries for discrete instruction experiments.

A batch includes all model, task and replicate combinations. Delivery is
idempotent by work identity. The state holds data only, never live components.
"""

from dataclasses import dataclass, replace
from itertools import product
from random import Random
from statistics import mean
from collections.abc import Callable
from pydantic import TypeAdapter
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored, Analysis, Study
from swarmauri_base.fitness.selection import ArchiveUpdate, Snapshot
from swarmauri_base.optimizers.decisions import (
    OptimizationContext,
    OptimizationDecision,
)
from swarmauri_base.programs.variation import (
    Text,
    Population,
    Plan,
    Option,
    Edit,
    Batch,
)
from swarmauri_base.termination_criteria.progress import Progress
from swarmauri_core.optimizers.IDecisionOptimizer import IDecisionOptimizer
from swarmauri_core.archives.IArchive import IArchive
from swarmauri_core.mutation_strategies.IMutationStrategy import (
    IMutationStrategy,
)
from swarmauri_core.recombinators.IRecombinator import IRecombinator
from swarmauri_core.termination_criteria.ITerminationCriterion import (
    ITerminationCriterion,
)
from swarmauri_core.evolution.IEvolutionEngine import IEvolutionEngine


from swarmauri_values.evolution.work import Work as Work, Answer as Answer


@dataclass(frozen=True)
class State:
    run: str
    pending: tuple[Work, ...]
    generation: int = 0
    population: tuple[Text, ...] = ()
    scores: tuple[Scored, ...] = ()
    replies: tuple[Answer, ...] = ()
    archive: Snapshot = Snapshot()
    history: tuple[float, ...] = ()
    reason: str = ""
    policy: str = ""
    design: str = ""
    outcomes: tuple[tuple[str, str, int, int], ...] = ()
    attempted: int = 0
    invalid: int = 0
    duplicates: int = 0

    def ask(self) -> tuple[Work, ...]:
        done = {a.work for a in self.replies}
        return tuple(w for w in self.pending if w not in done)

    def checkpoint(self) -> str:
        return _codec.dump_json(self).decode()

    @classmethod
    def restore(cls, data: str) -> "State":
        return _codec.validate_json(data, strict=True)


_codec = TypeAdapter(State)


@dataclass(frozen=True)
class Experiment:
    run: str
    objectives: tuple[Objective, ...]
    models: tuple[str, ...]
    tasks: tuple[str, ...]
    optimizer: IDecisionOptimizer[OptimizationContext, OptimizationDecision]
    mutation: IMutationStrategy[Plan, Batch]
    options: tuple[Option, ...]
    archive: IArchive[ArchiveUpdate, Snapshot]
    size: int = 1
    offspring: int = 1
    replicates: int = 1
    seed: int = 0
    generations: int = 20
    budget: int = 10000
    criteria: tuple[ITerminationCriterion[Progress, bool], ...] = ()
    target: float = 1
    tolerance: float = 0
    window: int = 3
    crossover: IRecombinator[Edit, Text] | None = None
    analyze: Callable[[Study], tuple[Analysis, ...]] | None = None
    adapt: Callable[[Study, tuple[Option, ...]], tuple[Option, ...]] | None = (
        None
    )

    def __post_init__(self):
        if (
            not self.run
            or not self.options
            or min(self.size, self.offspring, self.replicates) < 1
            or self.generations < 0
            or self.budget < 1
        ):
            raise ValueError("Invalid design")
        for axis in (self.models, self.tasks):
            if not axis or len(set(axis)) != len(axis) or not all(axis):
                raise ValueError("Invalid axis")
        Fitness(self.objectives, (0.0,) * len(self.objectives))

    def jobs(
        self, children: tuple[Text, ...], generation: int
    ) -> tuple[Work, ...]:
        Population(children)
        return tuple(
            Work(self.run, generation, c, m, t, i, self.seed + i)
            for c, m, t, i in product(
                children, self.models, self.tasks, range(self.replicates)
            )
        )

    def identity(self) -> str:
        """Pin routing, search settings and implementations across resumes."""
        import json
        from hashlib import sha256

        def kind(obj):
            cls = type(obj)
            return cls.__module__ + "." + cls.__qualname__

        data = [
            self.run,
            self.models,
            self.tasks,
            self.seed,
            self.replicates,
            self.generations,
            self.budget,
            self.target,
            self.tolerance,
            self.window,
            self.size,
            self.offspring,
            kind(self.optimizer),
            kind(self.mutation),
            kind(self.archive),
            kind(self.crossover),
            [kind(v) for v in self.criteria],
            [(o.name, o.unit, o.direction, o.limit) for o in self.objectives],
            [
                (
                    kind(o.operator),
                    o.text,
                    o.weight,
                    o.index,
                    o.failures,
                    o.wins,
                    o.trials,
                )
                for o in self.options
            ],
        ]
        return sha256(json.dumps(data, allow_nan=False).encode()).hexdigest()

    def start(self, parents: tuple[Text, ...]) -> State:
        work = self.jobs(parents, 0)
        if len(work) > self.budget:
            raise ValueError("Budget cannot cover baseline")
        return State(self.run, work, design=self.identity())


@dataclass(frozen=True)
class Step:
    experiment: Experiment
    state: State
    answers: tuple[Answer, ...]


def advance(request: Step, steady: bool) -> State:
    exp, state = request.experiment, request.state
    policy = "steady" if steady else "generational"
    if (
        state.design != exp.identity()
        or state.run != exp.run
        or state.policy not in ("", policy)
    ):
        raise ValueError("Checkpoint mismatch")
    replies = {a.work: a for a in state.replies}
    pending = set(state.pending)
    for a in request.answers:
        if a.work in replies:
            if replies[a.work] != a:
                raise ValueError("Conflicting retry")
            continue
        if a.work not in pending or a.fitness.objectives != exp.objectives:
            raise ValueError("Unexpected result")
        replies[a.work] = a
    if state.reason:
        return state
    accepted = tuple(
        sorted(
            replies.values(),
            key=lambda a: (
                a.work.generation,
                a.work.candidate.id,
                a.work.model,
                a.work.task,
                a.work.replicate,
            ),
        )
    )
    state = replace(state, replies=accepted, policy=policy)
    if state.ask():
        return state
    children = {w.candidate.id: w.candidate for w in state.pending}
    rows = []
    for k, c in children.items():
        observations = [
            replies[w].fitness for w in state.pending if w.candidate.id == k
        ]
        # Preserve per-task feasibility even when means hide a hard failure.
        scores = tuple(
            mean(col) for col in zip(*(r.values for r in observations))
        )
        rows.append(
            Scored(
                k,
                Fitness(
                    exp.objectives,
                    scores,
                    all(r.feasible for r in observations),
                ),
                parents=c.parents,
                operator=c.operator,
                failures=tuple(
                    sorted(
                        {
                            failure
                            for w in state.pending
                            if w.candidate.id == k
                            for failure in replies[w].failures
                        }
                    )
                ),
            )
        )
    new = tuple(rows)
    previous = state.scores
    # Parent comparisons use only the current offspring. Older survivors
    # may reference grandparents outside this generation.
    study = Study(
        tuple(replace(r, parents=()) for r in previous) + new,
        history=state.history,
    )
    from swarmauri_base.fitness.population import outcomes

    stats = {
        (op, edit): (wins, trials) for op, edit, wins, trials in state.outcomes
    }
    for child, kind, _ in outcomes(study):
        operator_key = (child.operator, children[child.id].edit)
        wins, trials = stats.get(operator_key, (0, 0))
        stats[operator_key] = (wins + int(kind == "beneficial"), trials + 1)
    state = replace(
        state,
        outcomes=tuple(
            (op, edit, *stats[(op, edit)]) for op, edit in sorted(stats)
        ),
    )
    gen = state.generation
    ctx = OptimizationContext(
        previous or new,
        new if previous else (),
        size=exp.size,
        seed=exp.seed + gen,
        generation=gen,
        archive=state.archive,
        analyses=exp.analyze(study) if exp.analyze else (),
        crossover_rate=0.5 if exp.crossover else 0.0,
    )
    decision = exp.optimizer.decide(ctx)
    candidates = {c.id: c for c in state.population} | children
    index = {r.id: r for r in previous + new}
    if (
        len(set(decision.survivors)) != len(decision.survivors)
        or len(decision.survivors) > exp.size
        or any(
            k not in index or not index[k].fitness.feasible
            for k in decision.survivors
        )
        or not set(decision.parents) <= set(decision.survivors)
    ):
        raise ValueError("Invalid optimization decision")
    survivors = tuple(index[k] for k in decision.survivors)
    state = replace(
        state,
        population=tuple(candidates[k] for k in decision.survivors),
        scores=survivors,
        pending=(),
        archive=exp.archive.update(ArchiveUpdate(state.archive, new)),
    )
    if not survivors:
        return replace(state, reason="no_feasible_candidate")
    history = state.history + (max(r.fitness.utilities[0] for r in survivors),)
    state = replace(state, history=history)
    progress = Progress(
        gen,
        len(accepted),
        history,
        exp.generations,
        exp.budget,
        exp.target,
        exp.tolerance,
        exp.window,
    )
    if gen >= exp.generations:
        return replace(state, reason="generation_limit")
    if len(accepted) >= exp.budget:
        return replace(state, reason="resource_budget")
    for criterion in exp.criteria:
        if criterion.stop(progress):
            return replace(state, reason=type(criterion).__name__)
    options = (
        exp.adapt(
            replace(study, survivors=decision.survivors, history=history),
            exp.options,
        )
        if exp.adapt
        else exp.options
    )

    def with_history(option: Option) -> Option:
        operator = getattr(option.operator, "operation", "")
        wins, trials = stats.get((operator, option.text), (0, 0))
        return replace(
            option, wins=option.wins + wins, trials=option.trials + trials
        )

    options = tuple(map(with_history, options))
    rng = Random(exp.seed + gen)
    proposed = []
    invalid = duplicates = attempts = 0
    if exp.crossover:
        for left, right in decision.pairs:
            left_parent, right_parent = candidates[left], candidates[right]
            cut = min(len(left_parent.program), len(right_parent.program))
            if cut > 1:
                edit = Edit(
                    left_parent,
                    index=rng.randrange(1, cut),
                    other=right_parent,
                    seed=rng.getrandbits(63),
                )
                attempts += 1
                try:
                    child = exp.crossover.combine(edit)
                except ValueError:
                    invalid += 1
                    continue
                proposed.append(child)
    for key in decision.parents:
        if rng.random() >= decision.mutation_rate:
            continue
        batch = exp.mutation.generate(
            Plan(
                (candidates[key],), options, exp.offspring, rng.getrandbits(63)
            )
        )
        proposed.extend(batch.children)
        attempts += batch.attempted
        invalid += batch.invalid
        duplicates += batch.duplicates
    seen = {c.program for c in state.population}
    distinct = []
    for candidate in proposed:
        if candidate.program in seen:
            duplicates += 1
            continue
        seen.add(candidate.program)
        distinct.append(replace(candidate, generation=gen + 1))
    state = replace(
        state,
        attempted=state.attempted + attempts,
        invalid=state.invalid + invalid,
        duplicates=state.duplicates + duplicates,
    )
    if not distinct:
        return replace(state, reason="no_variation")
    if steady:
        distinct = [rng.choice(distinct)]
    jobs = exp.jobs(tuple(distinct), gen + 1)
    if len(accepted) + len(jobs) > exp.budget:
        return replace(state, reason="resource_budget")
    return replace(state, generation=gen + 1, pending=jobs)


def run(
    engine: IEvolutionEngine[Step, State],
    experiment: Experiment,
    state: State,
    evaluate: Callable[[Work], Answer],
) -> State:
    while not state.reason:
        answers = tuple(evaluate(job) for job in state.ask())
        if any(a.work != w for w, a in zip(state.ask(), answers)):
            raise ValueError("Mismatched answer")
        state = engine.step(Step(experiment, state, answers))
    return state
