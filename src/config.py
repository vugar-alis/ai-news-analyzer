import os

from dotenv import load_dotenv

load_dotenv()


def get_database_url() -> str:
    database_url = os.getenv("DATABASE_URL")

    if database_url is None:
        raise ValueError("DATABASE_URL is not set")

    return database_url
