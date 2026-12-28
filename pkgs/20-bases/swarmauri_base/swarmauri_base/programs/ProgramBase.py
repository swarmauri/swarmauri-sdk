import copy
import logging
from typing import ClassVar

from swarmauri_core.programs.IProgram import IProgram

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

logger = logging.getLogger(__name__)


@ComponentBase.register_model()
class ProgramBase(IProgram, ComponentBase):
    """Program identity and deep cloning for interchangeable programs."""

    _program_type: ClassVar[str] = "base"
    resource: str | None = ResourceTypes.PROGRAM.value

    def clone(self) -> "IProgram":
        """
        Create a deep copy of this program.

        Returns:
            A new program instance with the same state
        """
        return copy.deepcopy(self)
