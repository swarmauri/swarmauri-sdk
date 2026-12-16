"""Load the packaged human-interaction Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "HumanInteractionSkill")
class HumanInteractionSkill(SkillBase):
    """Provide portable workflow instructions for human-interaction."""

    type: Literal["HumanInteractionSkill"] = "HumanInteractionSkill"

    @classmethod
    def from_default(cls) -> "HumanInteractionSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "human-interaction", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
