"""Load the packaged execution-monitoring Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "ExecutionMonitoringSkill")
class ExecutionMonitoringSkill(SkillBase):
    """Provide portable workflow instructions for execution-monitoring."""

    type: Literal["ExecutionMonitoringSkill"] = "ExecutionMonitoringSkill"

    @classmethod
    def from_default(cls) -> "ExecutionMonitoringSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "execution-monitoring", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
