from swarmauri_evaluator_channel_binding import ChannelBindingEvaluator

provider = ChannelBindingEvaluator()
print(
    provider.evaluate(
        "Lee sent plans to Pat via email.",
        event=dict(actor="Lee", action="send", theme="plans", recipient="Pat"),
        channel="email",
    )
)
