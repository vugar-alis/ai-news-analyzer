import pytest

from news import News, NewsAnalyzer


def test_valid_news():

    article = News("OpenAI releases new model", "AI")

    assert article.is_valid() is True


# def test_invalid_news_empty_title():
#     article = News("", "AI")
#     assert article.is_valid() is False


# def test_invalid_news_wrong_category_type():
#     article = News("OpenAI releases new model", ["AI", "Tech"])
#     assert article.is_valid() is False


# def test_invalid_news_empty_category():
#     article = News("OpenAI releases new model", "")
#     assert article.is_valid() is False


@pytest.mark.parametrize(
    "title, category",
    [
        pytest.param("", "AI", id="Empty title"),
        pytest.param("OpenAI", "", id="Empty category"),
        pytest.param("OpenAI", ["AI"], id="Wrong category type"),
    ],
)
def test_invalid_news(title, category):
    article = News(title, category)

    assert article.is_valid() is False


@pytest.mark.parametrize(
    "title, category",
    [
        pytest.param("OpenAI releases new model", "AI"),
        pytest.param("Azerbaijan wins the World Cup", "Sports"),
        pytest.param("SpaceX share prices rise", "Economy"),
    ],
)
def test_valid_news_parametrized(title, category):
    article = News(title, category)

    assert article.is_valid()


def test_get_news_by_category(news: list[News[str, str]], analyzer: NewsAnalyzer):

    result = analyzer.get_news_by_category(news, "AI")

    expected = [news[0], news[2]]
    assert result == expected
    # analyzer = NewsAnalyzer()
    # result = analyzer.get_news_by_category(news, "AI")

    # assert len(result) == 2
    # assert result[0].category == "AI"
    # assert result[1].category == "AI"


def test_get_news_by_title():
    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.get_news_by_title(news, "openai")
    expected = [news[0]]
    assert expected == result


def test_get_news_by_title_not_found():
    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.get_news_by_title(news, "bitcoin")
    assert result == []


def test_get_valid_news():
    news = [
        News("OpenAI releases new model", "AI"),
        News("", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    analyzer = NewsAnalyzer()
    result = list(analyzer.get_valid_news(news))
    expected = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
    ]
    assert result == expected


def create_news(data):
    return News(data["title"], data["category"])


def test_create_news_missing_category():
    data = {"title": "OpenAI releases new model"}
    with pytest.raises(KeyError) as exc_info:
        create_news(data)
    assert exc_info.value.args[0] == "category"


@pytest.mark.parametrize(
    "data, expected_exception",
    [
        ({"title": "OpenAI"}, KeyError),
        (None, TypeError),
    ],
)
def test_create_news_errors(data, expected_exception):
    with pytest.raises(expected_exception):
        create_news(data)


def test_create_news():
    data = {"title": "OpenAI releases new model", "category": "AI"}
    result = create_news(data)
    assert isinstance(result, News)
    assert result.title == "OpenAI releases new model"
    assert result.category == "AI"


def test_get_category_stats():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]
    analyzer = NewsAnalyzer()
    result = analyzer.get_category_stats(news, "AI")
    assert result["count"] == 2
    assert "average_title_length" in result
    assert "longest_title" in result
    assert result["average_title_length"] == 23.5
    assert result["longest_title"] == "OpenAI releases new model"


def test_get_category_stats_when_longest_news_is_none(monkeypatch):
    analyzer = NewsAnalyzer()

    def fake_get_longest_news(self, news):
        return None

    monkeypatch.setattr(NewsAnalyzer, "get_longest_news", fake_get_longest_news)
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    result = analyzer.get_category_stats(news, "AI")
    assert result is None


def test_get_category_stats_category_not_found():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]
    analyzer = NewsAnalyzer()
    result = analyzer.get_category_stats(news, "Bitcoin")
    assert result is None


def test_news_str():
    article = News("OpenAI releases new model", "AI")

    assert str(article) == "OpenAI releases new model [AI]"


def test_news_repr():
    article = News("OpenAI releases new model", "AI")

    assert repr(article) == ("News(title='OpenAI releases new model', category='AI')")


def test_get_most_common_category():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_most_common_category(news)

    assert result == "AI"


def test_get_most_common_category_empty():
    news = [
        News("", "AI"),
        News("Oil prices rise", []),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_most_common_category(news)

    assert result is None


def test_get_categories():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_categories(news)

    assert result == {"AI", "Economy"}


def test_get_categories_empty():
    news = [
        News("", "AI"),
        News("Oil prices rise", []),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_categories(news)

    assert result == set()


def test_get_titles():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_titles(news)

    assert result == [
        "OpenAI releases new model",
        "New AI agent announced",
        "Oil prices rise",
    ]


def test_get_title_lengths():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_title_lengths(news)

    assert result == [6, 15, 8]


def test_get_average_title_length():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_average_title_length(news)
    assert result == (6 + 15 + 8) / 3


def test_get_average_title_length_empty():

    analyzer = NewsAnalyzer()

    result = analyzer.get_average_title_length([])

    assert result is None


def test_get_longest_news():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_longest_news(news)

    assert result is news[1]


def test_get_longest_news_empty():
    analyzer = NewsAnalyzer()

    result = analyzer.get_longest_news([])

    assert result is None


def test_get_shortest_news():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_shortest_news(news)

    assert result is news[0]


def test_get_shortest_news_empty():
    analyzer = NewsAnalyzer()

    result = analyzer.get_shortest_news([])

    assert result is None


def test_has_ai_news():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI releases new model", "AI"),
        News("Azerbaijan increases gas exports", "Energy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.has_ai_news(news)

    assert result is True


def test_has_ai_news_no_ai():
    news = [
        News("Oil prices rise", "Economy"),
        News("Azerbaijan increases gas exports", "Energy"),
        News("World Cup final announced", "Sports"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.has_ai_news(news)

    assert result is False


def test_all_news_valid():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI releases new model", "AI"),
        News("Azerbaijan increases gas exports", "Energy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.all_news_valid(news)

    assert result is True


def test_all_news_valid_with_invalid_news():
    news = [
        News("OpenAI", "AI"),
        News("", "AI"),
        News("Oil prices rise", "Economy"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.all_news_valid(news)

    assert result is False


def test_get_ai_news():
    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.get_ai_news(news)
    expected = [news[0], news[2]]
    assert len(result) == 2
    assert result == expected


def test_get_ai_news_no_ai():
    news = [
        News("Oil prices rise", "Economy"),
        News("Azerbaijan increases gas exports", "Energy"),
        News("World Cup final announced", "Sports"),
    ]
    analyzer = NewsAnalyzer()
    result = analyzer.get_ai_news(news)
    assert result == []


def test_get_long_titles():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
        News("", "AI"),
    ]

    min_length = 8
    analyzer = NewsAnalyzer()
    result = analyzer.get_long_titles(news, min_length)
    assert result == [news[1], news[2]]


def test_get_long_titles_no_matches():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
        News("", "AI"),
    ]

    min_length = 100
    analyzer = NewsAnalyzer()
    result = analyzer.get_long_titles(news, min_length)
    assert result == []


def test_get_ai_titles():
    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
        News("", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.get_ai_titles(news)
    expected = ["OpenAI releases new model", "New AI agent announced"]
    assert result == expected


def test_filter_news():
    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
        News("", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.filter_news(news, News.is_ai)
    expected = [news[0], news[2], news[3]]
    assert len(result) == 3
    assert result == expected


def test_transform_news():

    news = [
        News("OpenAI releases new model", "AI"),
        News("Oil prices rise", "Economy"),
        News("New AI agent announced", "AI"),
        News("", "AI"),
    ]

    expected = [
        "OpenAI releases new model",
        "Oil prices rise",
        "New AI agent announced",
        "",
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.transform_news(news, lambda article: article.title)
    assert result == expected


def test_sort_news():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI", "AI"),
        News("New AI agent announced", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.sort_news(news, key=lambda article: len(article.title))

    expected = [news[1], news[0], news[2]]
    assert result == expected


def test_sort_news_reverse():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI", "AI"),
        News("New AI agent announced", "AI"),
    ]

    analyzer = NewsAnalyzer()
    result = analyzer.sort_news(
        news, key=lambda article: len(article.title), reverse=True
    )

    expected = [news[2], news[0], news[1]]
    assert result == expected


def test_get_total_title_length():
    news = [
        News("OpenAI", "AI"),  # 6
        News("Oil prices rise", "Economy"),  # 15
        News("AI agent", "AI"),  # 8
    ]
    analyzer = NewsAnalyzer()
    result = analyzer.get_total_title_length(news)
    assert result == 29


def test_get_longest_title():
    news = [
        News("OpenAI", "AI"),
        News("Oil prices rise", "Economy"),
        News("AI agent", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_longest_title(news)

    assert result == "Oil prices rise"


def test_get_longest_title_empty():
    analyzer = NewsAnalyzer()

    result = analyzer.get_longest_title([])

    assert result is None


def test_search_news():
    news = [
        News("OpenAI releases new model", "AI"),
        News("New AI agent announced", "AI"),
        News("Oil prices rise", "Economy"),
        News("", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.search_news(news, "AI", "AI")
    expected = [news[0], news[1]]
    assert result == expected


def test_count_categories():
    news = [
        News("OpenAI", "AI"),
        News("New AI agent", "AI"),
        News("Oil prices rise", "Economy"),
        News("", "AI"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.count_categories(news)

    assert result == {"AI": 2, "Economy": 1}


def test_get_news_sorted_by_title():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI", "AI"),
        News("Azerbaijan news", "Politics"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_news_sorted_by_title(news)

    assert result == [news[2], news[0], news[1]]


def test_get_news_sorted_by_title_length():
    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI", "AI"),
        News("Azerbaijan news", "Politics"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_news_sorted_by_title_length(news)

    assert result == [news[1], news[0], news[2]]


def test_get_news_sorted_by_category():

    news = [
        News("Oil prices rise", "Economy"),
        News("OpenAI", "AI"),
        News("Azerbaijan news", "Politics"),
    ]

    analyzer = NewsAnalyzer()

    result = analyzer.get_news_sorted_by_category(news)

    assert result == [news[1], news[0], news[2]]
