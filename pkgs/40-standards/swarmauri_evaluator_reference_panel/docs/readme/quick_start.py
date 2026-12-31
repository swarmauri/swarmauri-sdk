from swarmauri_evaluator_reference_panel import ReferencePanelEvaluator

provider = ReferencePanelEvaluator()
print(
    provider.evaluate(
        {
            "a": dict(
                target="Wait here.",
                verbose="Please wait right here.",
                conventional="Please wait here.",
                overcompressed="Wait.",
            )
        },
        revision="1",
        rubric="exact",
        unit="word",
        split="test",
    ).tasks
)
