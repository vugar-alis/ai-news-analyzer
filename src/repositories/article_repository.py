from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.article import Article


class ArticleRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_all(self) -> list[Article]:
        result = await self.session.scalars(select(Article))
        return list(result.all())

    async def get_by_id(self, article_id: int) -> Article | None:
        return await self.session.get(Article, article_id)

    async def create(self, title: str, category: str) -> Article:
        article = Article(
            title=title,
            category=category,
        )

        self.session.add(article)
        await self.session.flush()

        return article

    async def delete(self, article: Article) -> None:
        await self.session.delete(article)
