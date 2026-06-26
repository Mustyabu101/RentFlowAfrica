from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, String, Boolean
import uuid


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    fullname = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False, index=True)

    password = Column(String, nullable=False)

    is_active = Column(Boolean, default=True)