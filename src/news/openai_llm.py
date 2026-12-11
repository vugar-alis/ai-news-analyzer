from openai import AsyncOpenAI

from config import get_openai_api_key
from news.schemas import NewsAnalysis


class OpenAILLM:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=get_openai_api_key())

    async def generate(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> str:
        response = await self.client.responses.create(
            model="gpt-4.1-mini",
            instructions=instructions,
            input=prompt,
        )
        return response.output_text

    async def analyze(
        self,
        prompt: str,
        *,
        instructions: str | None = None,
    ) -> NewsAnalysis:
        response = await self.client.responses.parse(
            model="gpt-4.1-mini",
            instructions=instructions,
            input=prompt,
            text_format=NewsAnalysis,
        )
        parsed = response.output_parsed
        if parsed is None:
            raise ValueError("The model did not return a parsed analysis.")

        return parsed

    async def close(self) -> None:
        await self.client.close()
