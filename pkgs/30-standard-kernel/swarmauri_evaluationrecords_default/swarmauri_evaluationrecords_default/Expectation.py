"""Describe a criterion and its source of authority."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import ExpectationBase


@ComponentBase.register_type(ExpectationBase, "Expectation")
class Expectation(ExpectationBase):
    """Describe a criterion and its source of authority."""

    type: Literal["Expectation"] = "Expectation"
