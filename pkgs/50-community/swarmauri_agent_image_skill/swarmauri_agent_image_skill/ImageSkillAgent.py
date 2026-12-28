"""Select packaged image skills and execute them through the image toolkit."""

import asyncio
import re
from collections.abc import Sequence
from typing import Literal

from pydantic import Field
from swarmauri_agent_image_tool import ImageAgentResult, ImageToolAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.skills.SkillBase import SkillBase
from swarmauri_base.skills.SkillCatalog import SkillCatalog
from swarmauri_core.messages.IMessage import IMessage
from swarmauri_skill_image_generation import ImageGenerationSkill
from swarmauri_skill_image_signing import ImageSigningSkill


@ComponentBase.register_type(AgentBase, "ImageSkillAgent")
class ImageSkillAgent(ImageToolAgent):
    """Run only the tools declared by the skills selected for a request."""

    type: Literal["ImageSkillAgent"] = "ImageSkillAgent"
    skills: list[SkillBase] = Field(
        default_factory=lambda: [
            ImageGenerationSkill.from_default(),
            ImageSigningSkill.from_default(),
        ],
        exclude=True,
    )

    def exec(
        self,
        input_str: str | IMessage | None = "",
        llm_kwargs: dict | None = None,
        *,
        skill_names: Sequence[str] | None = None,
    ) -> ImageAgentResult:
        """Select the image skills and run their declared toolset."""
        if llm_kwargs:
            raise ValueError(
                "Configure tool-step model options on the model instance"
            )
        prompt = self._prompt(input_str)
        catalog = SkillCatalog(
            self.skills,
            factories={
                name: lambda name=name: self.toolkit.get_tool_by_name(name)
                for name in self.toolkit.tools
            },
        )
        if skill_names is None:
            normalized = prompt.casefold()
            skill_names = [
                name
                for name, skill in catalog.skills.items()
                if any(
                    re.search(
                        r"\b" + re.escape(trigger.strip().casefold()) + r"\b",
                        normalized,
                    )
                    for trigger in skill.metadata.get("triggers", name).split(
                        ","
                    )
                    if trigger.strip()
                )
            ]
        missing = set(skill_names).difference(catalog.skills)
        if missing:
            raise ValueError(
                f"Unknown image skills: {', '.join(sorted(missing))}"
            )
        selected = [
            catalog.activate(name) for name in dict.fromkeys(skill_names)
        ]
        if not selected:
            raise ValueError(
                "No image skill matched. Supply an explicit skill name."
            )
        instructions = "\n\n".join(skill.instructions for skill in selected)
        return self._run(
            f"Image workflow instructions\n{instructions}\n\n"
            f"User request\n{prompt}",
            tool_names=catalog.active,
        )

    async def aexec(
        self,
        input_str: str | IMessage | None = "",
        llm_kwargs: dict | None = None,
        *,
        skill_names: Sequence[str] | None = None,
    ) -> ImageAgentResult:
        """Run skill selection and execution off the event loop."""
        return await asyncio.to_thread(
            self.exec, input_str, llm_kwargs, skill_names=skill_names
        )
