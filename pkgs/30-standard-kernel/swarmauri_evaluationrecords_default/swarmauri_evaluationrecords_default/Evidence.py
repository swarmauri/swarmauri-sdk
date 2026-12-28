"""Reference the origin and reliability of an observation."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import EvidenceBase


@ComponentBase.register_type(EvidenceBase, "Evidence")
class Evidence(EvidenceBase):
    """Reference the origin and reliability of an observation."""

    type: Literal["Evidence"] = "Evidence"
