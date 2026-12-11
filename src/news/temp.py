import asyncio
from typing import Protocol

from news.schemas import NewsAnalysis


class LLM(Protocol):
    async def generate(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> str: ...

    async def analyze(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> NewsAnalysis: ...


class FakeLLM:
    def __init__(self):
        self.last_prompt = ""
        self.last_instructions = None

    async def generate(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> str:
        return f"AI response to: {prompt}"

    async def analyze(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> NewsAnalysis:
        self.last_prompt = prompt

        self.last_instructions = instructions

        return NewsAnalysis(
            summary="Test summary",
            category="AI",
            key_points=[
                "First test point",
                "Second test point",
            ],
        )


class AnotherLLM:
    def __init__(self):
        self.last_prompt = ""
        self.last_instructions = None

    async def generate(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> str:
        return f"Another AI says: {prompt}"

    async def analyze(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> NewsAnalysis:
        self.last_prompt = prompt

        self.last_instructions = instructions

        return NewsAnalysis(
            summary="Test summary",
            category="AI",
            key_points=[
                "First test point",
                "Second test point",
            ],
        )


class FakeTestLLM:
    def __init__(self):
        self.last_prompt = ""
        self.last_instructions = None

    async def generate(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> str:
        self.last_prompt = prompt
        self.last_instructions = instructions
        return "Test response"

    async def analyze(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> NewsAnalysis:
        self.last_prompt = prompt

        self.last_instructions = instructions

        return NewsAnalysis(
            summary="Test summary",
            category="AI",
            key_points=[
                "First test point",
                "Second test point",
            ],
        )


class NewsAgent:
    def __init__(self, llm: LLM):
        self.llm = llm

    async def summarize(self, title: str) -> str:
        prompt = f"Summarize this news: {title}"

        instructions = (
            "You are a professional news analyst. "
            "Summarize news objectively and concisely. "
            "Do not invent facts."
        )

        return await self.llm.generate(
            prompt,
            instructions=instructions,
        )

    async def analyze_news(self, title: str) -> NewsAnalysis:
        prompt = f"Analyze this news: {title}"

        instructions = (
            "You are a professional news analyst. "
            "Analyze news objectively and concisely. "
            "Do not invent facts. "
            "Return a summary, category, and key points."
        )

        return await self.llm.analyze(
            prompt,
            instructions=instructions,
        )


async def main():
    llm = FakeTestLLM()
    agent = NewsAgent(llm)

    result = await agent.analyze_news("OpenAI releases a new model")
    print(result.model_dump())

    print(result)
    print(llm.last_prompt)
    print(llm.last_instructions)


if __name__ == "__main__":
    asyncio.run(main())
