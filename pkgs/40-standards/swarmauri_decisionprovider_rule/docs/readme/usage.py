import asyncio

from swarmauri_core.decisions import Decision, Observation
from swarmauri_decisionprovider_rule import RuleDecisionProvider


async def main():
    view = Observation(
        "review",
        "Prepare a brief",
        (("draft", "new"),),
        (Decision("start", "draft"), Decision("wait")),
    )
    provider = RuleDecisionProvider(rules=(lambda view: Decision("wait"),))
    print((await provider.decide(view)).action)


if __name__ == "__main__":
    asyncio.run(main())
