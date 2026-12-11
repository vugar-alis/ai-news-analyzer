import pytest

from news.temp import FakeTestLLM, NewsAgent


@pytest.mark.asyncio
async def test_news_agent_sends_correct_prompt():
    llm = FakeTestLLM()
    agent = NewsAgent(llm)

    await agent.summarize("OpenAI releases a new model")

    assert llm.last_prompt == "Summarize this news: OpenAI releases a new model"
