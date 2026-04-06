"""
User service: handles user registration, login, and profile retrieval.
"""

import logging
from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User
from app.core.security import get_password_hash, verify_password, create_access_token
from app.schemas.user import UserRegister

logger = logging.getLogger(__name__)


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Fetch a user by username."""
    return db.query(User).filter(User.username == username).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """Fetch a user by ID."""
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user_data: UserRegister) -> User:
    """Create a new user with hashed password."""
    hashed_password = get_password_hash(user_data.password)
    db_user = User(
        username=user_data.username,
        password=hashed_password,
        nickname=user_data.nickname or user_data.username,
        phone=user_data.phone or "",
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    logger.info("User created: %s (id=%d)", db_user.username, db_user.id)
    return db_user


def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    """Authenticate a user by username and password."""
    user = get_user_by_username(db, username)
    if not user:
        logger.warning("Authentication failed: user '%s' not found", username)
        return None
    try:
        if not verify_password(password, user.password):
            logger.warning("Authentication failed: wrong password for user '%s'", username)
            return None
    except Exception as e:
        logger.error("Password verify error for user '%s': %s", username, str(e))
        return None
    logger.info("User authenticated: %s", username)
    return user


def generate_token_for_user(user: User) -> str:
    """Generate a JWT token for the given user."""
    return create_access_token(data={"sub": str(user.id)})
