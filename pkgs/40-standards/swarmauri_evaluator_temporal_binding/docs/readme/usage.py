from swarmauri_evaluator_temporal_binding import TemporalBindingEvaluator

provider = TemporalBindingEvaluator()
print(
    provider.evaluate(
        "Ava pays after Friday.",
        anchors=["Ava", "pays"],
        relation="by",
        value="Friday",
    )
)
