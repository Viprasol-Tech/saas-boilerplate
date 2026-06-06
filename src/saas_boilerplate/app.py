"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Application factory wiring settings, repositories, services, and routers.
"""

from __future__ import annotations

from fastapi import FastAPI

from saas_boilerplate import __version__
from saas_boilerplate.api.routes import (
    auth_router,
    health_router,
    org_router,
    project_router,
)
from saas_boilerplate.core.config import Settings, get_settings
from saas_boilerplate.core.errors import register_exception_handlers
from saas_boilerplate.core.logging import configure_logging
from saas_boilerplate.repositories.memory import (
    InMemoryOrganizationRepository,
    InMemoryProjectRepository,
    InMemoryUserRepository,
)
from saas_boilerplate.services.auth import AuthService
from saas_boilerplate.services.projects import ProjectService


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build and configure a :class:`FastAPI` application instance."""

    settings = settings or get_settings()
    configure_logging("DEBUG" if settings.debug else "INFO")

    app = FastAPI(title=settings.app_name, version=__version__)

    users = InMemoryUserRepository()
    orgs = InMemoryOrganizationRepository()
    projects = InMemoryProjectRepository()

    app.state.settings = settings
    app.state.auth_service = AuthService(users=users, orgs=orgs, settings=settings)
    app.state.project_service = ProjectService(projects=projects)

    register_exception_handlers(app)

    app.include_router(health_router)
    app.include_router(auth_router)
    app.include_router(org_router)
    app.include_router(project_router)

    return app


app = create_app()
