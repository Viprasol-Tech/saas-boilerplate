"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Authentication and signup orchestration.
"""

from __future__ import annotations

import uuid

from saas_boilerplate.core.config import Settings
from saas_boilerplate.core.errors import AuthError, ConflictError, NotFoundError
from saas_boilerplate.core.security import (
    create_token,
    hash_password,
    verify_password,
    verify_token,
)
from saas_boilerplate.domain.models import Organization, Role, User
from saas_boilerplate.repositories.base import (
    OrganizationRepository,
    UserRepository,
)


class AuthService:
    """Coordinates user/org creation and token issuance."""

    def __init__(
        self,
        *,
        users: UserRepository,
        orgs: OrganizationRepository,
        settings: Settings,
    ) -> None:
        self._users = users
        self._orgs = orgs
        self._settings = settings

    def signup(
        self, *, email: str, password: str, organization_name: str
    ) -> tuple[User, Organization]:
        """Create an organization and its owner user."""

        if self._users.get_by_email(email) is not None:
            raise ConflictError("A user with this email already exists.")
        org = self._orgs.add(Organization(id=str(uuid.uuid4()), name=organization_name))
        user = self._users.add(
            User(
                id=str(uuid.uuid4()),
                email=email,
                password_hash=hash_password(password),
                organization_id=org.id,
                role=Role.OWNER,
            )
        )
        return user, org

    def login(self, *, email: str, password: str) -> str:
        """Validate credentials and return a signed token."""

        user = self._users.get_by_email(email)
        if user is None or not verify_password(password, user.password_hash):
            raise AuthError("Invalid email or password.")
        return create_token(
            user.id,
            secret=self._settings.secret_key,
            ttl_seconds=self._settings.token_ttl_seconds,
        )

    def authenticate(self, token: str) -> User:
        """Resolve a bearer token to its user or raise :class:`AuthError`."""

        subject = verify_token(token, secret=self._settings.secret_key)
        if subject is None:
            raise AuthError("Invalid or expired token.")
        user = self._users.get(subject)
        if user is None:
            raise AuthError("User no longer exists.")
        return user

    def get_organization(self, org_id: str) -> Organization:
        """Return the organization for ``org_id`` or raise if missing."""

        org = self._orgs.get(org_id)
        if org is None:
            raise NotFoundError("Organization not found.")
        return org
