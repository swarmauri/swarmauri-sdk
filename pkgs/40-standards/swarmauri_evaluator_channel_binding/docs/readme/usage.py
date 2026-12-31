from swarmauri_evaluator_channel_binding import ChannelBindingEvaluator

provider = ChannelBindingEvaluator()
print(
    provider.evaluate(
        "Lee sent plans to Pat. Bo replied by mail.",
        event=dict(actor="Lee", action="send", theme="plans", recipient="Pat"),
        channel="mail",
    )
)
