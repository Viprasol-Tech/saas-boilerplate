# Contributing

Thanks for your interest in improving **SaaS Boilerplate** by Viprasol Tech!

## Development setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Before you open a PR

Run the full local gate — it mirrors CI exactly:

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src
python -m pytest
```

All four must pass. Add tests for any behavior change; the suite runs fully
offline (in-memory repositories, FastAPI `TestClient` — no DB or network).

## Guidelines

- Keep modules focused and typed (`mypy --strict` clean).
- Match the existing module header on new source files.
- Conventional, descriptive commit messages are appreciated.
- Be respectful — see our [Code of Conduct](CODE_OF_CONDUCT.md).

## Reporting issues

Use the GitHub issue templates. For security reports, follow
[SECURITY.md](SECURITY.md) instead of filing a public issue.
