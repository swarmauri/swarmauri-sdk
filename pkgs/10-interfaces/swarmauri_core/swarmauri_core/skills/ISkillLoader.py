from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Iterable

from swarmauri_core.skills.ISkill import ISkill


class ISkillLoader(ABC):
    """Interface for objects that discover and load skill bundles."""

    @abstractmethod
    def discover(
        self, source: str | Path | Iterable[str | Path]
    ) -> Iterable[object]:
        """Return lightweight metadata without activating instructions."""
        pass

    @abstractmethod
    def load(
        self, source: str | Path, skill_name: str | None = None
    ) -> ISkill:
        """Activate one complete skill bundle."""
        pass

    @abstractmethod
    def activate(
        self, source: str | Path, skill_name: str | None = None
    ) -> ISkill:
        """Explicit alias for loading/activating a selected skill bundle."""
        pass

    @abstractmethod
    def load_resource(self, skill: ISkill, relative_path: str) -> bytes:
        """Read one resource from an activated skill bundle on demand."""
        pass
