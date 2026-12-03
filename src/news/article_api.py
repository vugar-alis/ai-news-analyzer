from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_session
from news.article_service import ArticleService
from news.schemas import ArticleCreate, ArticleResponse

router = APIRouter(prefix="/articles", tags=["Articles"])


@router.get("/", response_model=list[ArticleResponse])
async def get_articles(
    session: AsyncSession = Depends(get_session),
):
    service = ArticleService(session)
    return await service.get_all_articles()


@router.post("/", response_model=ArticleResponse, status_code=201)
async def create_article(
    article: ArticleCreate,
    session: AsyncSession = Depends(get_session),
):
    service = ArticleService(session)

    return await service.create_article(
        title=article.title,
        category=article.category,
    )


@router.get("/{article_id}", response_model=ArticleResponse)
async def get_article(
    article_id: int,
    session: AsyncSession = Depends(get_session),
):
    service = ArticleService(session)
    article = await service.get_article_by_id(article_id)

    if article is None:
        raise HTTPException(
            status_code=404,
            detail="Article not found",
        )

    return article


@router.delete("/{article_id}", status_code=204)
async def delete_article(
    article_id: int,
    session: AsyncSession = Depends(get_session),
) -> Response:
    service = ArticleService(session)
    deleted = await service.delete_article(article_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Article not found",
        )

    return Response(status_code=204)
