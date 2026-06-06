"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Request/response models for the HTTP API.
"""

from __future__ import annotations

from datetime import datetime
from typing import Generic, TypeVar

from pydantic import BaseModel, EmailStr, Field

from saas_boilerplate.domain.models import BillingPlan, Role

T = TypeVar("T")


class SignupRequest(BaseModel):
    """Payload to create an organization plus its owner account."""

    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    organization_name: str = Field(min_length=1, max_length=120)


class LoginRequest(BaseModel):
    """Credentials for issuing a token."""

    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):
    """A signed bearer token."""

    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """Public view of a user."""

    id: str
    email: EmailStr
    organization_id: str
    role: Role


class OrganizationResponse(BaseModel):
    """Public view of an organization."""

    id: str
    name: str
    plan: BillingPlan


class ProjectCreate(BaseModel):
    """Payload to create a project."""

    name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=2000)


class ProjectResponse(BaseModel):
    """Public view of a project."""

    id: str
    organization_id: str
    name: str
    description: str
    created_at: datetime


class Page(BaseModel, Generic[T]):
    """A paginated collection envelope."""

    items: list[T]
    total: int
    offset: int
    limit: int
