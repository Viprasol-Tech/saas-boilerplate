"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Domain error hierarchy and FastAPI exception handlers.
"""

from __future__ import annotations

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class AppError(Exception):
    """Base class for expected, mappable application errors."""

    status_code: int = status.HTTP_400_BAD_REQUEST
    code: str = "app_error"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class NotFoundError(AppError):
    """A requested entity does not exist."""

    status_code = status.HTTP_404_NOT_FOUND
    code = "not_found"


class ConflictError(AppError):
    """The request conflicts with existing state (e.g. duplicate email)."""

    status_code = status.HTTP_409_CONFLICT
    code = "conflict"


class AuthError(AppError):
    """Authentication failed or is missing."""

    status_code = status.HTTP_401_UNAUTHORIZED
    code = "unauthorized"


class AuthorizationError(AppError):
    """The caller lacks the required role/permission."""

    status_code = status.HTTP_403_FORBIDDEN
    code = "forbidden"


def register_exception_handlers(app: FastAPI) -> None:
    """Attach a JSON handler that maps :class:`AppError` to responses."""

    @app.exception_handler(AppError)
    async def _handle_app_error(_: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": exc.code, "message": exc.message}},
        )
