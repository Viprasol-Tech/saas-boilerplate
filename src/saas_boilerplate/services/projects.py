"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Tenant-scoped project (example resource) operations.
"""

from __future__ import annotations

import uuid

from saas_boilerplate.core.errors import NotFoundError
from saas_boilerplate.domain.models import Project
from saas_boilerplate.repositories.base import ProjectRepository


class ProjectService:
    """CRUD operations for the example resource, always tenant-scoped."""

    def __init__(self, *, projects: ProjectRepository) -> None:
        self._projects = projects

    def create(self, *, org_id: str, name: str, description: str) -> Project:
        """Create a project within ``org_id``."""

        return self._projects.add(
            Project(
                id=str(uuid.uuid4()),
                organization_id=org_id,
                name=name,
                description=description,
            )
        )

    def get(self, *, org_id: str, project_id: str) -> Project:
        """Fetch a project, enforcing tenant ownership."""

        project = self._projects.get(org_id, project_id)
        if project is None:
            raise NotFoundError("Project not found.")
        return project

    def list(
        self, *, org_id: str, offset: int, limit: int
    ) -> tuple[list[Project], int]:
        """Return a page of projects for ``org_id`` and the total count."""

        return self._projects.list_for_org(org_id, offset=offset, limit=limit)

    def delete(self, *, org_id: str, project_id: str) -> None:
        """Delete a project, enforcing tenant ownership."""

        if not self._projects.delete(org_id, project_id):
            raise NotFoundError("Project not found.")
