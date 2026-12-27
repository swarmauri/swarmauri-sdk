from swarmauri_provenance_w3c import W3cProvenance

print(
    W3cProvenance(
        agent="https://studio.example/agent",
        activity="https://studio.example/job/1",
    )
    .supports()
    .format
)
