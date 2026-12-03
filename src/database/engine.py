from sqlalchemy.ext.asyncio import create_async_engine

from config import get_database_url

engine = create_async_engine(
    get_database_url(),
    echo=True,
)
