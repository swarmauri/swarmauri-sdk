from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.measurements.pairwise import sorensen_dice


@ComponentBase.register_type(SemimetricBase, "SorensenDiceSemimetric")
class SorensenDiceSemimetric(SemimetricBase):
    """Sorensen-Dice semimetric on finite support sets."""

    type: Literal["SorensenDiceSemimetric"] = "SorensenDiceSemimetric"

    def distance(self, x, y) -> float:
        return sorensen_dice(x, y)
