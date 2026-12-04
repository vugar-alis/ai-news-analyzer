import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from database.base import Base
from database.session import get_session
from main import app


@pytest_asyncio.fixture
async def test_engine():
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        echo=False,
    )

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    yield engine

    await engine.dispose()


@pytest_asyncio.fixture
async def test_session_factory(test_engine):
    return async_sessionmaker(
        bind=test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )


@pytest_asyncio.fixture
async def client(test_session_factory):
    async def override_get_session():
        async with test_session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_session, None)


async def test_create_article(client: AsyncClient):
    response = await client.post(
        "/articles/",
        json={
            "title": "OpenAI releases a new model",
            "category": "AI",
        },
    )

    assert response.status_code == 201

    assert response.json() == {
        "id": 1,
        "title": "OpenAI releases a new model",
        "category": "AI",
    }


async def test_get_articles(client: AsyncClient):
    await client.post(
        "/articles/",
        json={
            "title": "OpenAI releases a new model",
            "category": "AI",
        },
    )

    response = await client.get("/articles/")

    assert response.status_code == 200

    assert response.json() == [
        {
            "id": 1,
            "title": "OpenAI releases a new model",
            "category": "AI",
        }
    ]


async def test_get_article_by_id(client: AsyncClient):
    await client.post(
        "/articles/",
        json={
            "title": "OpenAI releases a new model",
            "category": "AI",
        },
    )

    response = await client.get("/articles/1")

    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "title": "OpenAI releases a new model",
        "category": "AI",
    }


async def test_get_article_not_found(client: AsyncClient):
    response = await client.get("/articles/9999")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Article not found",
    }


async def test_delete_article(client: AsyncClient):
    await client.post(
        "/articles/",
        json={
            "title": "OpenAI releases a new model",
            "category": "AI",
        },
    )

    response = await client.delete("/articles/1")

    assert response.status_code == 204

    response_after_delete = await client.get("/articles/1")

    assert response_after_delete.status_code == 404
