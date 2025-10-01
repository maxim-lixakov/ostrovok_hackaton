from async_fastapi_jwt_auth import AuthJWT
from fastapi import HTTPException
from fastapi.security import HTTPBearer
from starlette.requests import Request


class RoleJWTBearer(HTTPBearer):
    def __init__(self, allowed_roles: list[str], auto_error: bool = True):
        super().__init__(auto_error=auto_error)
        self.allowed_roles = allowed_roles

    async def __call__(self, request: Request):
        authorize = AuthJWT(req=request)
        await authorize.jwt_required()
        user_id = await authorize.get_jwt_subject()
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        raw_jwt = await authorize.get_raw_jwt()
        role = raw_jwt.get("role")
        if role not in self.allowed_roles:
            raise HTTPException(status_code=403, detail="Forbidden")

        return {"user_id": user_id, "role": role}
