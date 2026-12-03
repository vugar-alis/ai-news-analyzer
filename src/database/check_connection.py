import asyncio

from sqlalchemy import text

from database.engine import engine


async def check_connection() -> None:
    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        print(f"Database connection successful: {result.scalar_one()}")


async def main() -> None:
    try:
        await check_connection()
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
