import asyncio

from swarmauri_intentresolver_llm import LLMIntentResolver


async def main():
    async def complete(prompt):
        return '{"question":"Which brief?"}'

    resolver = LLMIntentResolver(operations=("read",), complete=complete)
    intent = await resolver.resolve("show")
    print(intent.operation or intent.question)


if __name__ == "__main__":
    asyncio.run(main())
