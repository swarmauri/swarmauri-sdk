"""Load the packaged image-signing Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "ImageSigningSkill")
class ImageSigningSkill(SkillBase):
    """Provide portable workflow instructions for image-signing."""

    type: Literal["ImageSigningSkill"] = "ImageSigningSkill"

    @classmethod
    def from_default(cls) -> "ImageSigningSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "image-signing", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
