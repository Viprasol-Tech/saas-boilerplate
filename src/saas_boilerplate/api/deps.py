"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

FastAPI dependency wiring: settings, repositories, services, auth, RBAC.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Annotated

from fastapi import Depends, Request

from saas_boilerplate.core.config import Settings
from saas_boilerplate.core.errors import AuthError, AuthorizationError
from saas_boilerplate.domain.models import Role, User, role_satisfies
from saas_boilerplate.services.auth import AuthService
from saas_boilerplate.services.projects import ProjectService


def get_settings(request: Request) -> Settings:
    """Return the app-bound :class:`Settings`."""

    settings: Settings = request.app.state.settings
    return settings


def get_auth_service(request: Request) -> AuthService:
    """Return the app-bound :class:`AuthService`."""

    service: AuthService = request.app.state.auth_service
    return service


def get_project_service(request: Request) -> ProjectService:
    """Return the app-bound :class:`ProjectService`."""

    service: ProjectService = request.app.state.project_service
    return service


def get_current_user(
    request: Request,
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> User:
    """Resolve the bearer token in the ``Authorization`` header to a user."""

    header = request.headers.get("Authorization", "")
    scheme, _, token = header.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise AuthError("Missing bearer token.")
    return auth.authenticate(token)


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_role(required: Role) -> Callable[[User], User]:
    """Build a dependency enforcing a minimum role for the current user."""

    def _checker(user: CurrentUser) -> User:
        if not role_satisfies(user.role, required):
            raise AuthorizationError(f"Requires '{required}' role or higher.")
        return user

    return _checker
