from pydantic import BaseModel

from app.schemas.user_schema import UserResponse


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str | None = None


class AuthResponse(BaseModel):
    message: str
    user: UserResponse
