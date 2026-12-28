"""Load the packaged replanning Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "ReplanningSkill")
class ReplanningSkill(SkillBase):
    """Provide portable workflow instructions for replanning."""

    type: Literal["ReplanningSkill"] = "ReplanningSkill"

    @classmethod
    def from_default(cls) -> "ReplanningSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "replanning", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
