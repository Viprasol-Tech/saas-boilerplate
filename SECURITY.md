# Security Policy

## Supported versions

| Version | Supported |
| ------- | --------- |
| 0.1.x   | ✅        |

## Reporting a vulnerability

Please **do not** open a public issue for security vulnerabilities.

Email **[support@viprasol.com](mailto:support@viprasol.com)** with details and
reproduction steps. We aim to acknowledge reports within 3 business days and to
provide a remediation timeline after triage.

## Hardening notes

This is a boilerplate. Before production use:

- Set a strong, random `SAAS_SECRET_KEY` (never ship the default).
- Replace the in-memory repositories with a durable, transactional store.
- Replace the billing-plan stub with your real provider integration.
- Terminate TLS at your gateway and enforce secure transport.
