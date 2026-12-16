"""Load the packaged task-decomposition Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "TaskDecompositionSkill")
class TaskDecompositionSkill(SkillBase):
    """Provide portable workflow instructions for task-decomposition."""

    type: Literal["TaskDecompositionSkill"] = "TaskDecompositionSkill"

    @classmethod
    def from_default(cls) -> "TaskDecompositionSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "task-decomposition", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
