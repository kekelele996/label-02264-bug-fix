"""
Auth router: user registration, login, and profile.
"""

import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.user import UserRegister, UserLogin, UserInfo, UserWithToken
from app.services import user_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/register")
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    """Register a new user account."""
    existing = user_service.get_user_by_username(db, user_data.username)
    if existing:
        return {"code": 400, "message": "用户名已存在", "data": None}

    try:
        user = user_service.create_user(db, user_data)
        token = user_service.generate_token_for_user(user)
        user_info = UserInfo.model_validate(user)
        data = UserWithToken(token=token, user=user_info)
        return {"code": 200, "message": "注册成功", "data": data.model_dump()}
    except Exception as e:
        logger.error("Registration error: %s", str(e))
        return {"code": 500, "message": "注册失败，请稍后重试", "data": None}


@router.post("/login")
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    """Authenticate user and return token."""
    try:
        user = user_service.authenticate_user(db, login_data.username, login_data.password)
        if not user:
            return {"code": 401, "message": "用户名或密码错误", "data": None}

        token = user_service.generate_token_for_user(user)
        user_info = UserInfo.model_validate(user)
        data = UserWithToken(token=token, user=user_info)
        return {"code": 200, "message": "登录成功", "data": data.model_dump()}
    except Exception as e:
        logger.exception("Login error: %s", str(e))
        return {"code": 500, "message": f"登录失败: {str(e)}", "data": None}


@router.get("/profile")
def get_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile information."""
    user_info = UserInfo.model_validate(current_user)
    return {"code": 200, "message": "success", "data": user_info.model_dump()}
