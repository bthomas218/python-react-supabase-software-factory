import os

import psycopg
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_database_unconfigured(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    response = client.get("/api/status")

    assert response.status_code == 503
    assert response.json() == {"api": "reachable", "database": "unconfigured"}
    assert response.headers["cache-control"] == "no-store"


def test_database_unreachable(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://placeholder")

    def fail_to_connect(*args, **kwargs):
        raise psycopg.OperationalError("private connection details")

    monkeypatch.setattr(psycopg, "connect", fail_to_connect)
    response = client.get("/api/status")

    assert response.status_code == 503
    assert response.json() == {"api": "reachable", "database": "unreachable"}


@pytest.mark.skipif(not os.getenv("DATABASE_URL"), reason="Requires local Supabase")
def test_live_database():
    response = client.get("/api/status")

    assert response.status_code == 200
    assert response.json() == {"api": "reachable", "database": "reachable"}
    assert response.headers["cache-control"] == "no-store"
