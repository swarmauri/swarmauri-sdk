from swarmauri_base.experiments import ExperimentResult

item = ExperimentResult({"baseline": {"valid": True}}, "baseline")
assert item.selected == "baseline"
