import pytest

from news.schemas import NewsAnalysis
from news.temp import FakeTestLLM, NewsAgent


@pytest.mark.asyncio
async def test_analyze_news_returns_news_analysis():
    llm = FakeTestLLM()
    agent = NewsAgent(llm)

    result = await agent.analyze_news("OpenAI releases a new model")

    assert isinstance(result, NewsAnalysis)
    assert result.summary == "Test summary"
    assert result.category == "AI"
    assert result.key_points == [
        "First test point",
        "Second test point",
    ]
    assert llm.last_prompt == "Analyze this news: OpenAI releases a new model"
    assert llm.last_instructions == (
        "You are a professional news analyst. "
        "Analyze news objectively and concisely. "
        "Do not invent facts. "
        "Return a summary, category, and key points."
    )
