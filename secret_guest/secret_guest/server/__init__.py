import logging

from async_fastapi_jwt_auth import AuthJWT
from async_fastapi_jwt_auth.exceptions import AuthJWTException
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import async_engine_from_config

from secret_guest.db.factory import create_session_factory, get_uow
from secret_guest.exceptions.base import (
    ActionNotAllowedError,
    AlreadyExistsError,
    NotFoundError,
    SecretGuestError,
)
from secret_guest.server.api.router import api_router
from secret_guest.server.handler import (
    action_not_allowed_exception_handler,
    already_exists_exception_handler,
    authjwt_exception_handler,
    http_exception_handler,
    not_found_exception_handler,
    secret_guest_error_handler,
)
from secret_guest.server.services.unit_of_work import UnitOfWork
from secret_guest.server.settings import ServerAppSettings as Settings

__all__ = ["get_application", "application_factory"]


def application_factory(settings: Settings) -> FastAPI:
    logging.basicConfig(
        level=settings.logging.level,
        format=settings.logging.format,
    )

    application = FastAPI(
        title="SecretGuest",
        debug=settings.server.debug,
    )

    application.state.settings = settings
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @AuthJWT.load_config
    def get_jwt_settings():
        return settings.auth

    application.include_router(api_router)  # TODO: think here
    application.exception_handler(ActionNotAllowedError)(
        action_not_allowed_exception_handler,
    )
    application.exception_handler(AlreadyExistsError)(already_exists_exception_handler)
    application.exception_handler(NotFoundError)(not_found_exception_handler)
    application.exception_handler(SecretGuestError)(secret_guest_error_handler)
    application.exception_handler(AuthJWTException)(authjwt_exception_handler)
    application.exception_handler(HTTPException)(http_exception_handler)

    engine = async_engine_from_config(settings.database.model_dump(), prefix="")
    session_factory = create_session_factory(engine=engine)

    application.dependency_overrides.update(
        {
            Settings: lambda: settings,
            UnitOfWork: get_uow(session_factory, settings=settings),
        },
    )

    return application


def get_application() -> FastAPI:
    return application_factory(settings=Settings())
