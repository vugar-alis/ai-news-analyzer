from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


class ArticleCreate(BaseModel):
    title: str
    category: str


class ArticleUpdate(BaseModel):
    title: str | None = None
    category: str | None = None


class ArticleResponse(BaseModel):
    id: int
    title: str
    category: str


articles: dict[int, ArticleResponse] = {}

app = FastAPI()


@app.post(
    "/articles", response_model=ArticleResponse, status_code=status.HTTP_201_CREATED
)
def create_article(article: ArticleCreate):
    article_id = len(articles) + 1
    articles[article_id] = ArticleResponse(
        id=article_id,
        title=article.title,
        category=article.category,
    )
    return articles[article_id]


@app.get("/articles")
def get_articles(articles):
    return list(articles.values())


@app.get("/articles/{article_id}")
def get_article(article_id: int):
    if article_id not in articles:
        raise HTTPException(status_code=404, detail="Статья не найдена")
    article = articles.get(article_id)
    return article


@app.patch("/articles/{article_id}")
def update_article(article_id: int, article: ArticleUpdate):

    if article_id not in articles:
        raise HTTPException(
            status_code=404,
            detail="Статья не найдена",
        )

    update_data = article.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(articles[article_id], field, value)
    return articles[article_id]


@app.delete("/articles/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(article_id: int):
    article = articles.get(article_id)
    if article is None:
        raise HTTPException(status_code=404, detail="Статья не найдена")
    del articles[article_id]
    return None
