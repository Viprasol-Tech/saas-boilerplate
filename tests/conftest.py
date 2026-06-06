"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Shared pytest fixtures: an offline TestClient and helper factories.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from saas_boilerplate.app import create_app
from saas_boilerplate.core.config import Settings


@pytest.fixture
def client() -> Iterator[TestClient]:
    """A fresh TestClient backed by isolated in-memory repositories."""

    settings = Settings(secret_key="test-secret", environment="test")
    app = create_app(settings)
    with TestClient(app) as test_client:
        yield test_client


def signup_and_login(
    client: TestClient, email: str, org: str, password: str = "passw0rd!"
) -> str:
    """Sign up an owner and return a bearer token."""

    resp = client.post(
        "/auth/signup",
        json={"email": email, "password": password, "organization_name": org},
    )
    assert resp.status_code == 201, resp.text
    login = client.post("/auth/login", json={"email": email, "password": password})
    assert login.status_code == 200, login.text
    token: str = login.json()["access_token"]
    return token


def auth_header(token: str) -> dict[str, str]:
    """Build an Authorization header from a token."""

    return {"Authorization": f"Bearer {token}"}
