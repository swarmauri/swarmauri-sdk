from __future__ import annotations

from pathlib import Path
from typing import Annotated

from pydantic import Field
from swarmauri_core.skills.ISkill import ISkill
from swarmauri_core.skills.ISkillLoader import ISkillLoader

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class SkillLoaderBase(ISkillLoader, ComponentBase):
    """Shared provider-neutral loader helpers."""

    resource: Annotated[
        str,
        resource_aliases(ResourceTypes.SKILL_LOADER.value, "ComponentBase"),
    ] = Field(default=ResourceTypes.SKILL_LOADER.value, frozen=True)

    def activate(
        self, source: str | Path, skill_name: str | None = None
    ) -> ISkill:
        """Load the selected bundle through this loader."""
        return self.load(source, skill_name=skill_name)

    @staticmethod
    def resolve_root(path: str | Path) -> Path:
        root = Path(path).expanduser().resolve()
        if not root.exists() or not root.is_dir():
            raise FileNotFoundError(
                f"Skill path does not exist or is not a directory: {root}"
            )
        return root

    @staticmethod
    def ensure_contained(root: Path, candidate: Path) -> Path:
        resolved = candidate.expanduser().resolve()
        try:
            resolved.relative_to(root)
        except ValueError as exc:
            raise ValueError(
                f"Skill resource escapes skill root: {candidate}"
            ) from exc
        return resolved
