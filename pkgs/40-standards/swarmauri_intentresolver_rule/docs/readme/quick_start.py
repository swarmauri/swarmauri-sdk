import asyncio

from swarmauri_intentresolver_rule import RuleIntentResolver


async def main():
    resolver = RuleIntentResolver(routes={"show brief": "read"})
    intent = await resolver.resolve("show brief")
    print(intent.operation or intent.question)


if __name__ == "__main__":
    asyncio.run(main())
