"""Load the packaged task-management Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "TaskManagementSkill")
class TaskManagementSkill(SkillBase):
    """Provide portable workflow instructions for task-management."""

    type: Literal["TaskManagementSkill"] = "TaskManagementSkill"

    @classmethod
    def from_default(cls) -> "TaskManagementSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "task-management", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
