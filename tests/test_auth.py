"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com)."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tests.conftest import auth_header, signup_and_login


def test_signup_creates_owner(client: TestClient) -> None:
    resp = client.post(
        "/auth/signup",
        json={
            "email": "owner@acme.io",
            "password": "passw0rd!",
            "organization_name": "Acme",
        },
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["email"] == "owner@acme.io"
    assert body["role"] == "owner"


def test_duplicate_signup_conflicts(client: TestClient) -> None:
    signup_and_login(client, "dup@acme.io", "Acme")
    resp = client.post(
        "/auth/signup",
        json={
            "email": "dup@acme.io",
            "password": "passw0rd!",
            "organization_name": "Other",
        },
    )
    assert resp.status_code == 409
    assert resp.json()["error"]["code"] == "conflict"


def test_login_bad_password(client: TestClient) -> None:
    signup_and_login(client, "u@acme.io", "Acme")
    resp = client.post(
        "/auth/login", json={"email": "u@acme.io", "password": "wrong-pass"}
    )
    assert resp.status_code == 401


def test_me_requires_token(client: TestClient) -> None:
    resp = client.get("/auth/me")
    assert resp.status_code == 401


def test_me_returns_user(client: TestClient) -> None:
    token = signup_and_login(client, "me@acme.io", "Acme")
    resp = client.get("/auth/me", headers=auth_header(token))
    assert resp.status_code == 200
    assert resp.json()["email"] == "me@acme.io"


def test_invalid_token_rejected(client: TestClient) -> None:
    resp = client.get("/auth/me", headers=auth_header("not.a.real.token"))
    assert resp.status_code == 401
