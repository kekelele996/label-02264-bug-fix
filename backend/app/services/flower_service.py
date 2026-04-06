"""
Flower service: handles flower listing, search, categories, and recommendations.
"""

import logging
from typing import List, Optional, Tuple

from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.flower import Flower

logger = logging.getLogger(__name__)


def get_flower_list(
    db: Session,
    page: int = 1,
    page_size: int = 12,
    keyword: Optional[str] = "",
    category: Optional[str] = "",
    sort: Optional[str] = "default",
) -> Tuple[List[Flower], int]:
    """Get paginated flower list with optional search and filter."""
    query = db.query(Flower).filter(Flower.status == 1)

    # Keyword search
    if keyword:
        query = query.filter(
            or_(
                Flower.name.like(f"%{keyword}%"),
                Flower.description.like(f"%{keyword}%"),
                Flower.category.like(f"%{keyword}%"),
            )
        )

    # Category filter
    if category:
        query = query.filter(Flower.category == category)

    # Get total count before pagination
    total = query.count()

    # Sorting
    if sort == "price_asc":
        query = query.order_by(Flower.price.asc())
    elif sort == "price_desc":
        query = query.order_by(Flower.price.desc())
    elif sort == "sales":
        query = query.order_by(Flower.sales.desc())
    elif sort == "newest":
        query = query.order_by(Flower.created_at.desc())
    else:
        query = query.order_by(Flower.id.asc())

    # Pagination
    offset = (page - 1) * page_size
    flowers = query.offset(offset).limit(page_size).all()

    logger.debug(
        "Flower list query: page=%d, page_size=%d, keyword=%s, category=%s, sort=%s, total=%d",
        page, page_size, keyword, category, sort, total,
    )
    return flowers, total


def get_flower_by_id(db: Session, flower_id: int) -> Optional[Flower]:
    """Get a single flower by ID."""
    return db.query(Flower).filter(Flower.id == flower_id, Flower.status == 1).first()


def get_flower_by_id_admin(db: Session, flower_id: int) -> Optional[Flower]:
    """Get flower by ID (admin, any status)."""
    return db.query(Flower).filter(Flower.id == flower_id).first()


def get_flower_list_admin(
    db: Session,
    page: int = 1,
    page_size: int = 12,
    keyword: Optional[str] = "",
    category: Optional[str] = "",
    status: Optional[int] = None,
) -> Tuple[List[Flower], int]:
    """Get paginated flower list (admin, includes off-sale)."""
    query = db.query(Flower)
    if status is not None:
        query = query.filter(Flower.status == status)
    if keyword:
        query = query.filter(
            or_(
                Flower.name.like(f"%{keyword}%"),
                Flower.description.like(f"%{keyword}%"),
                Flower.category.like(f"%{keyword}%"),
            )
        )
    if category:
        query = query.filter(Flower.category == category)
    total = query.count()
    flowers = (
        query.order_by(Flower.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return flowers, total


def update_flower_status(db: Session, flower_id: int, status: int) -> Flower:
    """Update flower status (1=on sale, 0=off sale)."""
    flower = db.query(Flower).filter(Flower.id == flower_id).first()
    if not flower:
        raise ValueError("鲜花不存在")
    flower.status = status
    db.commit()
    db.refresh(flower)
    return flower


def update_flower(db: Session, flower_id: int, data: dict) -> Flower:
    """Update flower fields."""
    flower = db.query(Flower).filter(Flower.id == flower_id).first()
    if not flower:
        raise ValueError("鲜花不存在")
    for key, value in data.items():
        if hasattr(flower, key):
            setattr(flower, key, value)
    db.commit()
    db.refresh(flower)
    return flower


def create_flower(db: Session, data: dict) -> Flower:
    """Create a new flower."""
    flower = Flower(**data)
    db.add(flower)
    db.commit()
    db.refresh(flower)
    return flower


def get_categories(db: Session) -> List[str]:
    """Get all distinct flower categories."""
    results = (
        db.query(Flower.category)
        .filter(Flower.status == 1)
        .distinct()
        .order_by(Flower.category)
        .all()
    )
    return [r[0] for r in results]


def get_hot_flowers(db: Session, limit: int = 10) -> List[Flower]:
    """Get hot/popular flowers."""
    return (
        db.query(Flower)
        .filter(Flower.status == 1, Flower.is_hot == True)
        .order_by(Flower.sales.desc())
        .limit(limit)
        .all()
    )


def get_recommend_flowers(db: Session, limit: int = 10) -> List[Flower]:
    """Get recommended flowers (new + recommend flagged)."""
    return (
        db.query(Flower)
        .filter(
            Flower.status == 1,
            or_(Flower.is_recommend == True, Flower.is_new == True),
        )
        .order_by(Flower.created_at.desc())
        .limit(limit)
        .all()
    )
