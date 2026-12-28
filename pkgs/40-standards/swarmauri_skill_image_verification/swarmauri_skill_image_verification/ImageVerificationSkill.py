"""Load the packaged image-verification Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "ImageVerificationSkill")
class ImageVerificationSkill(SkillBase):
    """Provide portable workflow instructions for image-verification."""

    type: Literal["ImageVerificationSkill"] = "ImageVerificationSkill"

    @classmethod
    def from_default(cls) -> "ImageVerificationSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "image-verification", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
