from swarmauri_evolutionstrategy_deterministicfirst import (
    DeterministicFirstEvolutionStrategy,
)

p = DeterministicFirstEvolutionStrategy()
rows = {"A": {"x": False}, "B": {"x": True}}
print(
    p.evolve("A", rows["A"], rows.get, limit=2, propose=lambda *_: ["B"])[
        "selected"
    ]
)
