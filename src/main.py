from fastapi import FastAPI

from news.article_api import router as article_router

app = FastAPI(
    title="AI News Analyzer",
    description="API for analyzing and managing news articles",
    version="0.1.0",
)

app.include_router(article_router)
