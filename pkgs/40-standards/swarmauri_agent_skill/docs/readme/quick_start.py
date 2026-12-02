from swarmauri_agent_skill import SkillAgent
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.skills.SkillBase import SkillBase


def create_agent(llm: LLMBase, skill: SkillBase) -> SkillAgent:
    return SkillAgent(llm=llm, skills=[skill], require_skill=True)
