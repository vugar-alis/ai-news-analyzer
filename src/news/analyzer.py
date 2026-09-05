from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from functools import reduce
from typing import Any, Protocol, TypedDict, TypeVar

T = TypeVar("T")


class NewsLike(Protocol):
    title: str
    category: str

    def is_valid(self) -> bool: ...

    def is_ai(self) -> bool: ...


class Comparable(Protocol):
    def __lt__(self, other: Any) -> bool: ...


class CategoryStats(TypedDict):
    count: int
    average_title_length: float | None
    longest_title: str


@dataclass
class News:
    title: str
    category: str

    def __str__(self):
        return f"{self.title} [{self.category}]"

    def is_valid(self):
        return (
            isinstance(self.title, str)
            and bool(self.title)
            and isinstance(self.category, str)
            and bool(self.category)
        )

    def is_ai(self):
        return self.category == "AI"


class NewsAnalyzer:
    def count_categories(self, news: list[News]) -> Counter[str]:
        valid_news = self.get_valid_news(news)
        categories = [article.category for article in valid_news]
        return Counter(categories)

    def get_most_common_category(self, news: list[News]) -> str | None:
        valid_news = self.get_valid_news(news)
        if not valid_news:
            return None
        categories = [article.category for article in valid_news]
        return Counter(categories).most_common(1)[0][0]

    def get_categories(self, news: list[News]) -> set[str]:
        valid_news = self.get_valid_news(news)
        return {article.category for article in valid_news}

    def get_titles(self, news: list[News]) -> list[str]:
        return self.transform_news(news, lambda article: article.title)

    def get_title_lengths(self, news: Sequence[NewsLike]) -> list[int]:
        return self.transform_news(news, lambda article: len(article.title))

    def get_average_title_length(self, news: Sequence[NewsLike]) -> float | None:
        lengths = self.get_title_lengths(news)
        if not lengths:
            return None
        return sum(lengths) / len(lengths)

    def get_category_stats(
        self, news: list[News], category: str
    ) -> CategoryStats | None:

        cat_news = self.get_news_by_category(self.get_valid_news(news), category)
        if not cat_news:
            return None

        longest_news = self.get_longest_news(cat_news)
        if longest_news is None:
            return None
        stats: CategoryStats = {
            "count": len(cat_news),
            "average_title_length": self.get_average_title_length(cat_news),
            "longest_title": longest_news.title,
        }
        return stats

    def get_news_sorted_by_title(self, news: Sequence[NewsLike]) -> list[NewsLike]:
        valid_news = self.get_valid_news(news)
        return sorted(valid_news, key=lambda article: article.title)

    def get_news_sorted_by_title_length(
        self, news: Sequence[NewsLike]
    ) -> list[NewsLike]:
        valid_news = self.get_valid_news(news)
        return self.sort_news(valid_news, key=lambda article: len(article.title))

    def get_news_sorted_by_category(self, news: Sequence[NewsLike]) -> list[NewsLike]:
        valid_news = self.get_valid_news(news)
        return self.sort_news(valid_news, key=lambda article: article.category)

    def get_longest_news(self, news: Sequence[NewsLike]) -> NewsLike | None:
        valid_news = self.get_valid_news(news)
        if not valid_news:
            return None
        else:
            return max(valid_news, key=lambda article: len(article.title))

    def get_shortest_news(self, news: Sequence[NewsLike]) -> NewsLike | None:
        valid_news = self.get_valid_news(news)
        if not valid_news:
            return None
        else:
            return min(valid_news, key=lambda article: len(article.title))

    def has_ai_news(self, news: list[News]) -> bool:
        return any(article.is_ai() for article in news)

    def all_news_valid(self, news: list[News]) -> bool:
        return all(article.is_valid() for article in news)

    def get_ai_news(self, news: Sequence[NewsLike]) -> list[NewsLike]:
        return list(filter(lambda article: article.is_ai(), news))

    def get_news_by_title(
        self, news: Sequence[NewsLike], keyword: str
    ) -> list[NewsLike]:
        return self.filter_news(
            news,
            lambda article: keyword.lower() in article.title.lower(),
        )

    def get_news_by_category(
        self, news: Sequence[NewsLike], category: str
    ) -> list[NewsLike]:
        return self.filter_news(news, lambda article: article.category == category)

    def get_long_titles(self, news: list[News], min_length: int) -> list[News]:
        valid_news = list(filter(News.is_valid, news))
        return list(
            filter(lambda article: len(article.title) >= min_length, valid_news)
        )

    def get_ai_titles(self, news: list[News]) -> list[str]:
        return [
            article.title for article in news if article.is_valid() and article.is_ai()
        ]

    def filter_news(
        self, news: Sequence[NewsLike], condition: Callable[[NewsLike], bool]
    ) -> list[NewsLike]:
        return list(filter(condition, news))

    def transform_news(
        self, news: Sequence[NewsLike], transform: Callable[[NewsLike], T]
    ) -> list[T]:
        return list(map(transform, news))

    def sort_news(
        self,
        news: Sequence[NewsLike],
        key: Callable[[NewsLike], Comparable],
        reverse: bool = False,
    ) -> list[NewsLike]:
        return sorted(news, key=key, reverse=reverse)

    def get_valid_news(self, news: Sequence[NewsLike]) -> list[NewsLike]:
        return self.filter_news(news, lambda article: article.is_valid())

    def get_total_title_length(self, news: list[News]) -> int:
        valid_news = self.get_valid_news(news)
        title_len = self.get_title_lengths(valid_news)
        return reduce(lambda a, b: a + b, title_len)

    def get_longest_title(self, news: list[News]) -> str | None:
        valid_news = self.get_valid_news(news)
        if not valid_news:
            return None

        return max(valid_news, key=lambda article: len(article.title)).title

    def search_news(
        self, news: Sequence[NewsLike], keyword: str, category: str
    ) -> list[NewsLike]:
        valid_news = self.get_valid_news(news)
        cat_news = self.get_news_by_category(valid_news, category)
        return self.get_news_by_title(cat_news, keyword)
