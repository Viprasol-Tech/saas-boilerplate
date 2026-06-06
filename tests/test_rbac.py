"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com)."""

from __future__ import annotations

from fastapi.testclient import TestClient

from saas_boilerplate.domain.models import Role
from saas_boilerplate.services.auth import AuthService
from tests.conftest import auth_header, signup_and_login


def _demote_user_to_member(client: TestClient, email: str) -> None:
    """Force the in-memory user to MEMBER to exercise RBAC denial."""

    auth: AuthService = client.app.state.auth_service  # type: ignore[attr-defined]
    user = auth._users.get_by_email(email)
    assert user is not None
    user.role = Role.MEMBER


def test_owner_can_create_project(client: TestClient) -> None:
    token = signup_and_login(client, "owner@acme.io", "Acme")
    resp = client.post("/projects", json={"name": "P1"}, headers=auth_header(token))
    assert resp.status_code == 201


def test_member_cannot_create_project(client: TestClient) -> None:
    token = signup_and_login(client, "member@acme.io", "Acme")
    _demote_user_to_member(client, "member@acme.io")
    resp = client.post("/projects", json={"name": "P1"}, headers=auth_header(token))
    assert resp.status_code == 403
    assert resp.json()["error"]["code"] == "forbidden"


def test_member_can_still_list(client: TestClient) -> None:
    token = signup_and_login(client, "m2@acme.io", "Acme")
    _demote_user_to_member(client, "m2@acme.io")
    resp = client.get("/projects", headers=auth_header(token))
    assert resp.status_code == 200
