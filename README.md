<p align="center"><img src="docs/assets/logo.png" width="120"></p>

# SaaS Boilerplate

> A production-shaped, multi-tenant FastAPI backend you can fork and ship on day one.

*Built and maintained by [Viprasol Tech](https://viprasol.com) — Fintech Experts. Full-Stack Builders.*

[![CI](https://img.shields.io/github/actions/workflow/status/Viprasol-Tech/saas-boilerplate/ci.yml?style=flat-square)](https://github.com/Viprasol-Tech/saas-boilerplate/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg?style=flat-square)](https://www.python.org/)
[![Ruff](https://img.shields.io/badge/lint-ruff-261230.svg?style=flat-square)](https://github.com/astral-sh/ruff)
[![Telegram](https://img.shields.io/badge/Telegram-help-26A5E4.svg?style=flat-square)](https://t.me/viprasol_help)
[![Stars](https://img.shields.io/github/stars/Viprasol-Tech/saas-boilerplate?style=flat-square)](https://github.com/Viprasol-Tech/saas-boilerplate/stargazers)

---

## ✨ Features

- 🏢 **Multi-tenant** organizations as a hard tenant boundary
- 👤 **Users & signup** that provisions an org and its owner in one call
- 🔐 **Token auth** with signed, expiring bearer tokens (stdlib HMAC, no JWT lib)
- 🛡️ **RBAC** with an ordered `owner` > `admin` > `member` role hierarchy
- 📦 **Org-scoped resources** demonstrated by a `Project` example entity
- 💳 **Billing-plan stub** (`free` / `pro` / `enterprise`) on each organization
- 📄 **Pagination** with a typed `Page[T]` envelope and configurable bounds
- 🩺 **Health & readiness** probes for orchestrators
- 🧱 **Repository interfaces** with swappable in-memory implementations
- 📋 **Structured JSON logging** out of the box
- 🚨 **Consistent error handler** mapping domain errors to clean JSON
- ✅ **Fully offline tests** — 12+ TestClient cases, no DB or network
- 🐳 **Docker-first** quickstart with `Dockerfile` + `docker-compose.yml`

## 🚀 Quickstart

### Docker (recommended)

```bash
docker compose up --build
# API now on http://localhost:8000  •  docs at /docs
```

### Local Python

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
uvicorn saas_boilerplate.app:app --reload
```

### Run the offline demo & tests

```bash
python examples/demo.py
pytest
```

## 🧑‍💻 Usage

```python
from fastapi.testclient import TestClient
from saas_boilerplate.app import create_app
from saas_boilerplate.core.config import Settings

client = TestClient(create_app(Settings(secret_key="dev-secret")))

client.post("/auth/signup", json={
    "email": "founder@startup.test",
    "password": "passw0rd!",
    "organization_name": "Startup Inc",
})
token = client.post("/auth/login", json={
    "email": "founder@startup.test", "password": "passw0rd!",
}).json()["access_token"]

headers = {"Authorization": f"Bearer {token}"}
project = client.post("/projects", json={"name": "First Project"}, headers=headers)
print(project.json())
```

## 🗺️ Roadmap

- [x] Token auth, RBAC, multi-tenant org scoping
- [x] In-memory repositories behind interfaces
- [x] Offline TestClient suite
- [ ] SQLAlchemy + Alembic repository implementation
- [ ] Refresh tokens and password reset flow
- [ ] Stripe-backed billing (replace the plan stub)
- [ ] Async background jobs and webhooks

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our
[Code of Conduct](CODE_OF_CONDUCT.md) before opening a pull request.

## 📬 Contact — Viprasol Tech Private Limited

- 🌐 Website: [viprasol.com](https://viprasol.com)
- ✉️ Email: [support@viprasol.com](mailto:support@viprasol.com)
- 💬 Telegram: [t.me/viprasol_help](https://t.me/viprasol_help) · 📱 WhatsApp: +91 96336 52112
- 🐙 GitHub: [@Viprasol-Tech](https://github.com/Viprasol-Tech) · 💼 [LinkedIn](https://www.linkedin.com/in/viprasol/) · 𝕏 [@viprasol](https://twitter.com/viprasol)

> *Viprasol Tech — fintech software, algorithmic trading systems, MT4/MT5 bots, AI voice agents, and B2B SaaS. Need a custom build? [Get in touch](mailto:support@viprasol.com).*

---

Licensed under the [MIT License](LICENSE) © 2025 Viprasol Tech Private Limited.
