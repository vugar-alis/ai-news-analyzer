import asyncio

from news.openai_llm import OpenAILLM
from news.temp import NewsAgent


async def main():
    llm = OpenAILLM()

    try:
        agent = NewsAgent(llm)

        result = await agent.summarize(
            "OpenAI releases a new AI model with improved reasoning capabilities."
        )

        print(result)

    finally:
        await llm.close()


if __name__ == "__main__":
    asyncio.run(main())
