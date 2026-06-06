"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

HTTP routers: health, auth, organization, and projects.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status

from saas_boilerplate.api.deps import (
    CurrentUser,
    get_auth_service,
    get_project_service,
    get_settings,
    require_role,
)
from saas_boilerplate.api.schemas import (
    LoginRequest,
    OrganizationResponse,
    Page,
    ProjectCreate,
    ProjectResponse,
    SignupRequest,
    TokenResponse,
    UserResponse,
)
from saas_boilerplate.core.config import Settings
from saas_boilerplate.domain.models import Role, User
from saas_boilerplate.services.auth import AuthService
from saas_boilerplate.services.projects import ProjectService

health_router = APIRouter(tags=["system"])
auth_router = APIRouter(prefix="/auth", tags=["auth"])
org_router = APIRouter(prefix="/organization", tags=["organization"])
project_router = APIRouter(prefix="/projects", tags=["projects"])


@health_router.get("/health")
def health() -> dict[str, str]:
    """Liveness probe."""

    return {"status": "ok"}


@health_router.get("/ready")
def ready() -> dict[str, str]:
    """Readiness probe."""

    return {"status": "ready"}


@auth_router.post(
    "/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def signup(
    payload: SignupRequest,
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> User:
    """Register a new organization with an owner account."""

    user, _ = auth.signup(
        email=payload.email,
        password=payload.password,
        organization_name=payload.organization_name,
    )
    return user


@auth_router.post("/login", response_model=TokenResponse)
def login(
    payload: LoginRequest,
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> TokenResponse:
    """Exchange credentials for a signed bearer token."""

    token = auth.login(email=payload.email, password=payload.password)
    return TokenResponse(access_token=token)


@auth_router.get("/me", response_model=UserResponse)
def me(user: CurrentUser) -> User:
    """Return the authenticated user."""

    return user


@org_router.get("", response_model=OrganizationResponse)
def get_organization(
    user: CurrentUser,
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> OrganizationResponse:
    """Return the caller's organization, including its billing plan stub."""

    org = auth.get_organization(user.organization_id)
    return OrganizationResponse(id=org.id, name=org.name, plan=org.plan)


@project_router.post(
    "", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED
)
def create_project(
    payload: ProjectCreate,
    user: Annotated[User, Depends(require_role(Role.ADMIN))],
    projects: Annotated[ProjectService, Depends(get_project_service)],
) -> ProjectResponse:
    """Create a project (requires admin or owner)."""

    project = projects.create(
        org_id=user.organization_id,
        name=payload.name,
        description=payload.description,
    )
    return ProjectResponse(**project.model_dump())


@project_router.get("", response_model=Page[ProjectResponse])
def list_projects(
    user: CurrentUser,
    projects: Annotated[ProjectService, Depends(get_project_service)],
    settings: Annotated[Settings, Depends(get_settings)],
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0)] = 0,
) -> Page[ProjectResponse]:
    """List the caller organization's projects (paginated)."""

    effective_limit = limit or settings.default_page_size
    effective_limit = min(effective_limit, settings.max_page_size)
    items, total = projects.list(
        org_id=user.organization_id, offset=offset, limit=effective_limit
    )
    return Page[ProjectResponse](
        items=[ProjectResponse(**p.model_dump()) for p in items],
        total=total,
        offset=offset,
        limit=effective_limit,
    )


@project_router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: str,
    user: CurrentUser,
    projects: Annotated[ProjectService, Depends(get_project_service)],
) -> ProjectResponse:
    """Fetch a single project within the caller's organization."""

    project = projects.get(org_id=user.organization_id, project_id=project_id)
    return ProjectResponse(**project.model_dump())


@project_router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_project(
    project_id: str,
    user: Annotated[User, Depends(require_role(Role.ADMIN))],
    projects: Annotated[ProjectService, Depends(get_project_service)],
) -> Response:
    """Delete a project (requires admin or owner)."""

    projects.delete(org_id=user.organization_id, project_id=project_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
