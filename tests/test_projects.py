"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com)."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tests.conftest import auth_header, signup_and_login


def test_project_crud_roundtrip(client: TestClient) -> None:
    token = signup_and_login(client, "crud@acme.io", "Acme")
    headers = auth_header(token)

    created = client.post(
        "/projects",
        json={"name": "Launch", "description": "Q3 launch"},
        headers=headers,
    )
    assert created.status_code == 201
    project_id = created.json()["id"]

    fetched = client.get(f"/projects/{project_id}", headers=headers)
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Launch"

    deleted = client.delete(f"/projects/{project_id}", headers=headers)
    assert deleted.status_code == 204

    missing = client.get(f"/projects/{project_id}", headers=headers)
    assert missing.status_code == 404


def test_pagination(client: TestClient) -> None:
    token = signup_and_login(client, "page@acme.io", "Acme")
    headers = auth_header(token)
    for i in range(5):
        client.post("/projects", json={"name": f"P{i}"}, headers=headers)

    resp = client.get("/projects?offset=0&limit=2", headers=headers)
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 5
    assert len(body["items"]) == 2
    assert body["limit"] == 2


def test_tenant_isolation(client: TestClient) -> None:
    token_a = signup_and_login(client, "a@one.io", "OrgOne")
    token_b = signup_and_login(client, "b@two.io", "OrgTwo")

    created = client.post(
        "/projects", json={"name": "Secret"}, headers=auth_header(token_a)
    )
    project_id = created.json()["id"]

    # Org B must not see or fetch Org A's project.
    cross = client.get(f"/projects/{project_id}", headers=auth_header(token_b))
    assert cross.status_code == 404

    listing = client.get("/projects", headers=auth_header(token_b))
    assert listing.json()["total"] == 0
