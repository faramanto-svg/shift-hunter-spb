import os
import psycopg
from psycopg.rows import dict_row


DATABASE_URL = os.getenv("DATABASE_URL")


async def init_db():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL не настроен")

    async with await psycopg.AsyncConnection.connect(
        DATABASE_URL,
        row_factory=dict_row
    ) as conn:

        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id BIGINT PRIMARY KEY,
                username TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await conn.execute("""
            CREATE TABLE IF NOT EXISTS shifts (
                id BIGSERIAL PRIMARY KEY,
                title TEXT NOT NULL,
                employer TEXT,
                salary NUMERIC(10,2),
                location TEXT,
                description TEXT,
                source_url TEXT UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await conn.execute("""
            CREATE TABLE IF NOT EXISTS favorites (
                user_id BIGINT REFERENCES users(id) ON DELETE CASCADE,
                shift_id BIGINT REFERENCES shifts(id) ON DELETE CASCADE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, shift_id)
            )
        """)

        await conn.commit()


async def save_shift(
    title,
    employer=None,
    salary=None,
    location=None,
    description=None,
    source_url=None
):
    async with await psycopg.AsyncConnection.connect(
        DATABASE_URL,
        row_factory=dict_row
    ) as conn:

        await conn.execute("""
            INSERT INTO shifts
            (title, employer, salary, location, description, source_url)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (source_url) DO NOTHING
        """, (
            title,
            employer,
            salary,
            location,
            description,
            source_url
        ))

        await conn.commit()
