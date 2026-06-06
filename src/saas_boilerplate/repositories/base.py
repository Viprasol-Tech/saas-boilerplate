"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Repository interfaces (ports). Implementations live alongside this module.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from saas_boilerplate.domain.models import Organization, Project, User


@runtime_checkable
class UserRepository(Protocol):
    """Persistence port for :class:`User` entities."""

    def add(self, user: User) -> User: ...

    def get(self, user_id: str) -> User | None: ...

    def get_by_email(self, email: str) -> User | None: ...


@runtime_checkable
class OrganizationRepository(Protocol):
    """Persistence port for :class:`Organization` entities."""

    def add(self, org: Organization) -> Organization: ...

    def get(self, org_id: str) -> Organization | None: ...


@runtime_checkable
class ProjectRepository(Protocol):
    """Persistence port for organization-scoped :class:`Project` entities."""

    def add(self, project: Project) -> Project: ...

    def get(self, org_id: str, project_id: str) -> Project | None: ...

    def list_for_org(
        self, org_id: str, *, offset: int, limit: int
    ) -> tuple[list[Project], int]: ...

    def delete(self, org_id: str, project_id: str) -> bool: ...
