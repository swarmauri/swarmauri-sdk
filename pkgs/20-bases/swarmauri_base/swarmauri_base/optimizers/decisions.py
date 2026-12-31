from swarmauri_values.evolution.decision import (
    OptimizationContext as OptimizationContext,
    OptimizationDecision as OptimizationDecision,
)


def decide(
    ctx: OptimizationContext,
    ids: tuple[str, ...],
    parents: tuple[str, ...] | None = None,
    pairs: tuple[tuple[str, str], ...] = (),
) -> OptimizationDecision:
    if (
        not set(ids) <= {r.id for r in ctx.selection().eligible()}
        or len(ids) > ctx.size
        or len(set(ids)) != len(ids)
    ):
        raise ValueError("Illegal survivor set")
    return OptimizationDecision(
        ids,
        ids if parents is None else parents,
        "selected" if ids else "no_feasible_candidate",
        pairs,
        ctx.mutation_rate,
        ctx.generation + 1,
    )
