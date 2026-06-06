"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

In-memory repository implementations for offline development and testing.
"""

from __future__ import annotations

from saas_boilerplate.domain.models import Organization, Project, User


class InMemoryUserRepository:
    """Dict-backed :class:`~saas_boilerplate.repositories.base.UserRepository`."""

    def __init__(self) -> None:
        self._by_id: dict[str, User] = {}
        self._by_email: dict[str, str] = {}

    def add(self, user: User) -> User:
        self._by_id[user.id] = user
        self._by_email[user.email.lower()] = user.id
        return user

    def get(self, user_id: str) -> User | None:
        return self._by_id.get(user_id)

    def get_by_email(self, email: str) -> User | None:
        user_id = self._by_email.get(email.lower())
        return self._by_id.get(user_id) if user_id else None


class InMemoryOrganizationRepository:
    """Dict-backed organization repository."""

    def __init__(self) -> None:
        self._by_id: dict[str, Organization] = {}

    def add(self, org: Organization) -> Organization:
        self._by_id[org.id] = org
        return org

    def get(self, org_id: str) -> Organization | None:
        return self._by_id.get(org_id)


class InMemoryProjectRepository:
    """Dict-backed, tenant-scoped project repository."""

    def __init__(self) -> None:
        self._by_id: dict[str, Project] = {}

    def add(self, project: Project) -> Project:
        self._by_id[project.id] = project
        return project

    def get(self, org_id: str, project_id: str) -> Project | None:
        project = self._by_id.get(project_id)
        if project is None or project.organization_id != org_id:
            return None
        return project

    def list_for_org(
        self, org_id: str, *, offset: int, limit: int
    ) -> tuple[list[Project], int]:
        items = [p for p in self._by_id.values() if p.organization_id == org_id]
        items.sort(key=lambda p: p.created_at)
        return items[offset : offset + limit], len(items)

    def delete(self, org_id: str, project_id: str) -> bool:
        if self.get(org_id, project_id) is None:
            return False
        del self._by_id[project_id]
        return True
