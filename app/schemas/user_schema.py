from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreate(BaseModel):
    fullname: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    fullname: str
    email: EmailStr
    is_active: bool
    model_config = ConfigDict(from_attributes=True)