from swarmauri_experimentrecords_default import ExperimentResult

item = ExperimentResult({"baseline": {"valid": True}}, "baseline")
assert item.selected == "baseline"
restored = ExperimentResult(**item.to_payload())
assert restored == item
