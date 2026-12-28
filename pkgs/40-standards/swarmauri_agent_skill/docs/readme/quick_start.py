import os

from swarmauri_agent_skill import SkillAgent
from swarmauri_base.llms.LLMBase import LLMBase
from swarmauri_base.skills.SkillBase import SkillBase


def create_agent(llm: LLMBase, skill: SkillBase) -> SkillAgent:
    return SkillAgent(llm=llm, skills=[skill], require_skill=True)


def main() -> None:
    from swarmauri_skill_local import LocalSkill
    from swarmauri_llm_groq import GroqToolModel

    llm = GroqToolModel(
        api_key=os.environ["GROQ_API_KEY"],
        name="openai/gpt-oss-20b",
    )
    skill = LocalSkill(
        name="release-summary",
        description="Summarize a release in one sentence.",
        instructions="Explain the user-facing change in one sentence.",
    )
    agent = create_agent(llm, skill)
    print(
        agent.exec("The SDK now supports loading skills from local folders.")
    )


if __name__ == "__main__":
    main()
