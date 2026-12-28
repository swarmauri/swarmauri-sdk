from swarmauri_benchmarkrecords_default import BenchmarkReport

item = BenchmarkReport((), 0, 1)
assert item.score == 0
restored = BenchmarkReport(**item.to_payload())
assert restored == item
