from pydantic import BaseModel, ConfigDict


class ArticleCreate(BaseModel):
    title: str
    category: str


class ArticleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    category: str


class NewsAnalysis(BaseModel):
    summary: str
    category: str
    key_points: list[str]
