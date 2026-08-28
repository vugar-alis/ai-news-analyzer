import pytest

from news.analyzer import News, NewsAnalyzer


@pytest.fixture
def news():
    return [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
    ]


@pytest.fixture
def analyzer():
    return NewsAnalyzer()
