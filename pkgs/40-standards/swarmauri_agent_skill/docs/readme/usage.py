from swarmauri_agent_skill import SkillAgent
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.skills.SkillBase import SkillBase


def review_draft(
    llm: LLMBase,
    drafting_skill: SkillBase,
    review_skill: SkillBase,
    draft: str,
):
    agent = SkillAgent(
        llm=llm,
        skills=[drafting_skill, review_skill],
        require_skill=True,
    )
    return agent.exec(
        f"Review this draft:\n{draft}",
        skill_names=[review_skill.name],
    )
