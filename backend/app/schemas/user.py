"""
User Pydantic schemas for request validation and response serialization.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    """Schema for user registration request."""

    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    password: str = Field(..., min_length=6, max_length=128, description="密码")
    nickname: Optional[str] = Field(default="", max_length=100, description="昵称")
    phone: Optional[str] = Field(default="", max_length=20, description="手机号")


class UserLogin(BaseModel):
    """Schema for user login request."""

    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")


class UserInfo(BaseModel):
    """Schema for user info in responses."""

    id: int
    username: str
    nickname: Optional[str] = ""
    phone: Optional[str] = ""
    avatar: Optional[str] = ""
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserWithToken(BaseModel):
    """Schema for login/register response data."""

    token: str
    user: UserInfo
