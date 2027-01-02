from swarmauri_evaluator_spatial_binding import SpatialBindingEvaluator

provider = SpatialBindingEvaluator()
print(
    provider.evaluate(
        "Lee sent plans to Pat from the office.",
        event=dict(actor="Lee", action="send", theme="plans", recipient="Pat"),
        place="office",
    )
)
