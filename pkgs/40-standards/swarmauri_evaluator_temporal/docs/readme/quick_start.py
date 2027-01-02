from swarmauri_evaluator_temporal import TemporalEvaluator

provider = TemporalEvaluator()
print(
    provider.evaluate(
        "At least 24 hours before arrival",
        hours=24,
        direction="before",
        event="arrival",
        bound="min",
    )
)
