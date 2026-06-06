"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Core domain entities and enums.
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


def _utcnow() -> datetime:
    return datetime.now(tz=UTC)


class Role(StrEnum):
    """Role of a user within an organization, ordered by privilege."""

    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"


class BillingPlan(StrEnum):
    """Subscription tier for an organization (stub)."""

    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


# Privilege rank: higher number == more privilege.
_ROLE_RANK: dict[Role, int] = {Role.MEMBER: 1, Role.ADMIN: 2, Role.OWNER: 3}


def role_satisfies(actual: Role, required: Role) -> bool:
    """Return ``True`` if ``actual`` meets or exceeds ``required``."""

    return _ROLE_RANK[actual] >= _ROLE_RANK[required]


class User(BaseModel):
    """A registered user account."""

    model_config = ConfigDict(frozen=False)

    id: str
    email: EmailStr
    password_hash: str
    organization_id: str
    role: Role = Role.MEMBER
    created_at: datetime = Field(default_factory=_utcnow)


class Organization(BaseModel):
    """A tenant boundary owning users and resources."""

    id: str
    name: str
    plan: BillingPlan = BillingPlan.FREE
    created_at: datetime = Field(default_factory=_utcnow)


class Project(BaseModel):
    """An organization-scoped example resource."""

    id: str
    organization_id: str
    name: str
    description: str = ""
    created_at: datetime = Field(default_factory=_utcnow)
