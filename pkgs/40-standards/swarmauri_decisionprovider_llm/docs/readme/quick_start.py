import asyncio

from swarmauri_core.decisions import Decision, Observation
from swarmauri_decisionprovider_llm import LLMDecisionProvider


async def main():
    view = Observation(
        "review",
        "Prepare a brief",
        (("draft", "new"),),
        (Decision("start", "draft"), Decision("wait")),
    )

    async def complete(prompt):
        return '{"action":"start","target":"draft"}'

    provider = LLMDecisionProvider(complete=complete)
    print((await provider.decide(view)).action)


if __name__ == "__main__":
    asyncio.run(main())
