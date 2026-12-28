from swarmauri_base._record_factory import record_factory
from swarmauri_base.experiments.ExperimentResultBase import (
    ExperimentResultBase,
)
from typing import Literal
from pydantic import Field
from swarmauri_core.experiments import IExperiment
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ExperimentBase(IExperiment, ComponentBase):
    resource: str = Field(default=ResourceTypes.EXPERIMENT.value, frozen=True)
    type: Literal["ExperimentBase"] = "ExperimentBase"

    @staticmethod
    def select(rows):
        """Keep the incumbent unless a verified strict superset exists."""

        result = record_factory(
            ExperimentResultBase, "swarmauri.experiment_results"
        )(rows, next(iter(rows)))
        incumbent = result.selected
        required = {k for k, v in rows[incumbent].items() if v}
        eligible = [
            key for key, row in rows.items() if all(row[k] for k in required)
        ]
        return record_factory(
            ExperimentResultBase, "swarmauri.experiment_results"
        )(rows, max(eligible, key=lambda key: sum(rows[key].values())))
