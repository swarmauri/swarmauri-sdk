from swarmauri_evaluator_temporal import TemporalEvaluator

provider = TemporalEvaluator()
print(
    provider.evaluate(
        "Within 24 hours",
        hours=24,
        direction="before",
        event="arrival",
        bound="min",
    )
)
