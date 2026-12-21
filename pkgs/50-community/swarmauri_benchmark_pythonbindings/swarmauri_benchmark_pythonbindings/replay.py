"""Replay archived check outcomes. No repository code or model is executed."""

import json
from pathlib import Path

from swarmauri_evolutionstrategy_costaware import CostAwareEvolutionStrategy
from swarmauri_evolutionstrategy_deterministicfirst import (
    DeterministicFirstEvolutionStrategy,
)


def replay():
    scores = {}
    data = json.loads(
        (Path(__file__).parent / "branch-replay.json").read_text()
    )

    def evaluate(edit):
        failed = set(data["failures"][edit])
        return {k: k not in failed for k in data["checks"]}

    domain = data["order"]

    parent = data["parent"]
    args = parent, evaluate(parent), evaluate

    def propose(*_):
        return data["proposals"]

    def repair(_):
        return data["neighborhood"]

    for name, candidates, model, neighbors in [
        ("enumeration", domain, None, None),
        ("constrained", [], propose, None),
        ("hybrid", [], propose, repair),
        ("deterministic_first", domain[:64], propose, repair),
    ]:
        result = DeterministicFirstEvolutionStrategy().evolve(
            *args,
            candidates=candidates,
            limit=len(domain),
            propose=model,
            neighbors=neighbors,
        )
        scores[name] = [
            result["selected"],
            len(result["attempts"]),
            sum(result["checks"].values()),
        ]

    routed = CostAwareEvolutionStrategy().evolve(
        *args,
        candidates=domain,
        limit=len(domain),
        **data["costs"],
        propose=lambda *_: (_ for _ in ()).throw(
            RuntimeError("Unexpected inference")
        ),
    )
    scores["routed"] = [
        routed["selected"],
        len(routed["attempts"]),
        sum(routed["checks"].values()),
    ]
    return scores
