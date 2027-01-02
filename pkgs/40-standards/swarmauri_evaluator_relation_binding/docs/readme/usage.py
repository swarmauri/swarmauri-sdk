from swarmauri_evaluator_relation_binding import RelationBindingEvaluator

provider = RelationBindingEvaluator()
print(
    provider.evaluate(
        "Sam must send files to Pat.",
        kind="transfer",
        actor="Sam",
        recipient="Pat",
        action="send",
        theme="files",
        modality="must",
    ).passed
)
