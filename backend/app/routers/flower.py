"""
Flower router: listing, detail, categories, hot, and recommended flowers.
"""

import logging
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.deps import get_db
from app.schemas.flower import FlowerInfo, FlowerListResponse
from app.services import flower_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/flowers", tags=["鲜花"])


@router.get("/categories/list")
def get_categories(db: Session = Depends(get_db)):
    """Get all flower categories."""
    categories = flower_service.get_categories(db)
    return {"code": 200, "message": "success", "data": categories}


@router.get("/hot/list")
def get_hot_flowers(db: Session = Depends(get_db)):
    """Get hot/popular flowers."""
    flowers = flower_service.get_hot_flowers(db)
    data = [FlowerInfo.model_validate(f).model_dump() for f in flowers]
    return {"code": 200, "message": "success", "data": data}


@router.get("/recommend/list")
def get_recommend_flowers(db: Session = Depends(get_db)):
    """Get recommended flowers."""
    flowers = flower_service.get_recommend_flowers(db)
    data = [FlowerInfo.model_validate(f).model_dump() for f in flowers]
    return {"code": 200, "message": "success", "data": data}


@router.get("")
def get_flower_list(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=100),
    keyword: Optional[str] = Query(default=""),
    category: Optional[str] = Query(default=""),
    sort: Optional[str] = Query(default="default"),
    db: Session = Depends(get_db),
):
    """Get paginated flower list with search and filter."""
    flowers, total = flower_service.get_flower_list(
        db, page=page, page_size=page_size,
        keyword=keyword, category=category, sort=sort,
    )
    flower_list = [FlowerInfo.model_validate(f).model_dump() for f in flowers]
    data = FlowerListResponse(
        list=flower_list, total=total, page=page, page_size=page_size
    )
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.get("/{flower_id}")
def get_flower_detail(flower_id: int, db: Session = Depends(get_db)):
    """Get flower detail by ID."""
    flower = flower_service.get_flower_by_id(db, flower_id)
    if not flower:
        return {"code": 404, "message": "鲜花不存在", "data": None}
    data = FlowerInfo.model_validate(flower)
    return {"code": 200, "message": "success", "data": data.model_dump()}
