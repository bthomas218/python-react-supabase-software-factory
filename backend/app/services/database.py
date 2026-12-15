import os

import psycopg

from app.schemas.status import DatabaseStatus


def check_database() -> DatabaseStatus:
    database_url = os.getenv("DATABASE_URL")
    if not database_url or not database_url.strip():
        return "unconfigured"

    try:
        with psycopg.connect(
            database_url,
            connect_timeout=2,
            options="-c statement_timeout=2000",
            autocommit=True,
        ) as connection:
            connection.execute("SELECT 1").fetchone()
    except psycopg.Error:
        return "unreachable"

    return "reachable"
