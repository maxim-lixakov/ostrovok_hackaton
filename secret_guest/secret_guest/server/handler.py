from async_fastapi_jwt_auth.exceptions import AuthJWTException
from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse

from secret_guest.exceptions.base import (
    ActionNotAllowedError,
    AlreadyExistsError,
    NotFoundError,
    SecretGuestError,
)


def secret_guest_error_handler(request: Request, exc: SecretGuestError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": str(exc)},
    )


def not_found_exception_handler(request: Request, exc: NotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": str(exc)},
    )


def already_exists_exception_handler(request: Request, exc: AlreadyExistsError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"message": str(exc)},
    )


def action_not_allowed_exception_handler(request: Request, exc: ActionNotAllowedError):
    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content={"message": str(exc)},
    )


def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": str(exc.detail)},
    )


def authjwt_exception_handler(request: Request, exc: AuthJWTException):
    return JSONResponse(status_code=exc.status_code, content={"message": exc.message})
