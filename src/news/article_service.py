from sqlalchemy.ext.asyncio import AsyncSession

from models.article import Article
from repositories.article_repository import ArticleRepository


class ArticleService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = ArticleRepository(session)

    async def create_article(self, title: str, category: str) -> Article:
        async with self.repository.session.begin():
            return await self.repository.create(title, category)

    async def get_all_articles(self) -> list[Article]:
        return await self.repository.get_all()

    async def get_article_by_id(self, article_id: int) -> Article | None:
        return await self.repository.get_by_id(article_id)

    async def delete_article(self, article_id: int) -> bool:
        async with self.repository.session.begin():
            article = await self.repository.get_by_id(article_id)

            if article is None:
                return False

            await self.repository.delete(article)
            return True
