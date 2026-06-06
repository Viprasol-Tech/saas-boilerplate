"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Offline end-to-end demo driving the API through an in-memory TestClient.

Run with: python examples/demo.py
"""

from __future__ import annotations

from fastapi.testclient import TestClient

from saas_boilerplate.app import create_app
from saas_boilerplate.core.config import Settings


def main() -> None:
    """Walk through signup, login, and project CRUD with no network/DB."""

    app = create_app(Settings(secret_key="demo-secret", environment="demo"))
    client = TestClient(app)

    client.post(
        "/auth/signup",
        json={
            "email": "founder@startup.test",
            "password": "passw0rd!",
            "organization_name": "Startup Inc",
        },
    )
    token = client.post(
        "/auth/login",
        json={"email": "founder@startup.test", "password": "passw0rd!"},
    ).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    org = client.get("/organization", headers=headers).json()
    print(f"Organization: {org['name']} (plan={org['plan']})")

    created = client.post(
        "/projects",
        json={"name": "First Project", "description": "Hello, multi-tenant!"},
        headers=headers,
    ).json()
    print(f"Created project: {created['id']} -> {created['name']}")

    page = client.get("/projects", headers=headers).json()
    print(f"Projects total={page['total']} returned={len(page['items'])}")


if __name__ == "__main__":
    main()
