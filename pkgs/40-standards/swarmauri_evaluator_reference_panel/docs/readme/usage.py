from swarmauri_evaluator_reference_panel import ReferencePanelEvaluator

provider = ReferencePanelEvaluator()
print(
    provider.evaluate(
        {
            "a": dict(
                target="Save it.",
                verbose="Please save it now.",
                conventional="Please save it.",
                overcompressed="Save.",
            )
        },
        revision="1",
        rubric="exact",
        unit="word",
        split="test",
    ).fingerprint
)
