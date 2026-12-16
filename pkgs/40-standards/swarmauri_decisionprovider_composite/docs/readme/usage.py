import asyncio

from swarmauri_core.decisions import Decision, Observation
from swarmauri_decisionprovider_composite import CompositeDecisionProvider
from swarmauri_decisionprovider_rule import RuleDecisionProvider


async def main():
    view = Observation(
        "review",
        "Prepare a brief",
        (("draft", "new"),),
        (Decision("start", "draft"), Decision("wait")),
    )
    first = RuleDecisionProvider(
        fallback=False, rules=(lambda view: Decision("wait"),)
    )
    provider = CompositeDecisionProvider(
        providers=(first, RuleDecisionProvider())
    )
    print((await provider.decide(view)).action)


if __name__ == "__main__":
    asyncio.run(main())
