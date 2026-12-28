from swarmauri_values.provenance import Status, VerificationResult

result = VerificationResult(Status.INVALID, ("Modified content",))
assert not result.trusted
print(result.status.value)
