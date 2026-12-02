"""Load the packaged image-generation Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "ImageGenerationSkill")
class ImageGenerationSkill(SkillBase):
    """Provide portable workflow instructions for image-generation."""

    type: Literal["ImageGenerationSkill"] = "ImageGenerationSkill"

    @classmethod
    def from_default(cls) -> "ImageGenerationSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "image-generation", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
