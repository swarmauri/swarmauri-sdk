import asyncio

from swarmauri_decisionrecords_default import Decision, DecisionObservation
from swarmauri_decisionprovider_llm import LLMDecisionProvider


async def main():
    view = DecisionObservation(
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
