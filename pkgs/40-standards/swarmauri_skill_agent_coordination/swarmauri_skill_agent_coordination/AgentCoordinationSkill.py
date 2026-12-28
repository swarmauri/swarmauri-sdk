"""Load the packaged agent-coordination Agent Skill."""

from importlib.resources import files
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase


@ComponentBase.register_type(SkillBase, "AgentCoordinationSkill")
class AgentCoordinationSkill(SkillBase):
    """Provide portable workflow instructions for agent-coordination."""

    type: Literal["AgentCoordinationSkill"] = "AgentCoordinationSkill"

    @classmethod
    def from_default(cls) -> "AgentCoordinationSkill":
        """Load the skill bundled with the installed package."""
        resource = files(__package__).joinpath(
            "skills", "agent-coordination", "SKILL.md"
        )
        return cls.from_markdown(resource.read_text(encoding="utf-8"))
