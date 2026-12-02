import argparse
import os
from pathlib import Path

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


def main() -> None:
    from swarmauri_llm_groq import GroqToolModel
    from swarmauri_skill_local import LocalSkill

    parser = argparse.ArgumentParser(
        description="Review a draft with SkillAgent."
    )
    parser.add_argument("drafting_skill", type=Path)
    parser.add_argument("review_skill", type=Path)
    parser.add_argument("draft", type=Path)
    args = parser.parse_args()

    llm = GroqToolModel(
        api_key=os.environ["GROQ_API_KEY"],
        name="openai/gpt-oss-20b",
    )
    print(
        review_draft(
            llm,
            LocalSkill.from_path(args.drafting_skill),
            LocalSkill.from_path(args.review_skill),
            args.draft.read_text(encoding="utf-8"),
        )
    )


if __name__ == "__main__":
    main()
