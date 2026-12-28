"""Runtime access to already loaded skill bundles."""

from abc import ABC, abstractmethod
from collections.abc import Mapping

from swarmauri_core.tools.ITool import ITool

from .ISkill import ISkill


class ISkillCatalog(ABC):
    """Expose available skills and only the tools activated by the host."""

    skills: Mapping[str, ISkill]
    active: Mapping[str, ITool]

    @abstractmethod
    def activate(self, name: str) -> ISkill:
        """Activate an installed skill and its approved tools."""

    @abstractmethod
    def read(self, name: str, path: str) -> bytes:
        """Read a declared resource from the named skill."""
