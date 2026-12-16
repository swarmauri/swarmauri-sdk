"""Load the packaged delegation Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "DelegationSkill")
class DelegationSkill(SkillBase):
    """Provide portable workflow instructions for delegation."""

    type: Literal["DelegationSkill"] = "DelegationSkill"

    @classmethod
    def from_default(cls) -> "DelegationSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "delegation", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
