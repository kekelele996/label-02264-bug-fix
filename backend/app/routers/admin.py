"""
Admin router: orders and flowers management.
"""

import logging
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user, get_admin_user
from app.models.user import User
from app.schemas.order import OrderInfo, OrderListResponse
from app.schemas.flower import FlowerInfo, FlowerListResponse, FlowerCreate, FlowerUpdate
from app.services import order_service, flower_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["管理后台"])


# ---------------------------------------------------------------------------
# Orders
# ---------------------------------------------------------------------------

@router.get("/orders")
def get_admin_orders(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=50),
    status: Optional[int] = Query(default=None, description="0=待付款,1=已付款,2=已发货,3=已完成,4=已取消"),
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Get all orders (admin)."""
    orders, total = order_service.get_all_orders(
        db, page=page, page_size=page_size, status=status
    )
    order_list = [OrderInfo.model_validate(o).model_dump() for o in orders]
    data = OrderListResponse(
        list=order_list, total=total, page=page, page_size=page_size
    )
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.get("/orders/{order_id}")
def get_admin_order_detail(
    order_id: int,
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Get order detail (admin)."""
    from app.models.order import Order
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        return {"code": 404, "message": "订单不存在", "data": None}
    data = OrderInfo.model_validate(order)
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.put("/orders/{order_id}/ship")
def admin_ship_order(
    order_id: int,
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Ship an order (admin)."""
    try:
        order_service.ship_order_admin(db, order_id)
        return {"code": 200, "message": "发货成功"}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


# ---------------------------------------------------------------------------
# Flowers
# ---------------------------------------------------------------------------

@router.get("/flowers")
def get_admin_flowers(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=12, ge=1, le=100),
    keyword: Optional[str] = Query(default=""),
    category: Optional[str] = Query(default=""),
    status: Optional[int] = Query(default=None, description="0=下架,1=上架"),
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Get all flowers (admin)."""
    flowers, total = flower_service.get_flower_list_admin(
        db,
        page=page,
        page_size=page_size,
        keyword=keyword,
        category=category,
        status=status,
    )
    flower_list = [FlowerInfo.model_validate(f).model_dump() for f in flowers]
    data = FlowerListResponse(
        list=flower_list, total=total, page=page, page_size=page_size
    )
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.get("/flowers/{flower_id}")
def get_admin_flower_detail(
    flower_id: int,
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Get flower detail (admin)."""
    flower = flower_service.get_flower_by_id_admin(db, flower_id)
    if not flower:
        return {"code": 404, "message": "鲜花不存在", "data": None}
    data = FlowerInfo.model_validate(flower)
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.put("/flowers/{flower_id}/status")
def update_flower_status_admin(
    flower_id: int,
    status: int = Query(..., ge=0, le=1),
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Update flower status (admin)."""
    try:
        flower = flower_service.update_flower_status(db, flower_id, status)
        data = FlowerInfo.model_validate(flower)
        return {"code": 200, "message": "更新成功", "data": data.model_dump()}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


@router.put("/flowers/{flower_id}")
def update_flower(
    flower_id: int,
    flower_data: FlowerUpdate,
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Update flower (admin)."""
    try:
        data = flower_data.model_dump(exclude_unset=True)
        flower = flower_service.update_flower(db, flower_id, data)
        result = FlowerInfo.model_validate(flower)
        return {"code": 200, "message": "更新成功", "data": result.model_dump()}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


@router.post("/flowers")
def create_flower(
    flower_data: FlowerCreate,
    admin: User = Depends(get_admin_user),
    db: Session = Depends(get_db),
):
    """Create flower (admin)."""
    try:
        data = flower_data.model_dump()
        flower = flower_service.create_flower(db, data)
        result = FlowerInfo.model_validate(flower)
        return {"code": 200, "message": "创建成功", "data": result.model_dump()}
    except Exception as e:
        logger.exception("Create flower error: %s", str(e))
        return {"code": 500, "message": str(e), "data": None}
