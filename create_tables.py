"""Run once after setting DATABASE_URL to create all tables.
Usage: python create_tables.py
"""
import asyncio
from bot.db.session import engine
from bot.db.models import Base


async def main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created.")


if __name__ == "__main__":
    asyncio.run(main())
