"""
Order router: create, list, detail, and cancel orders.
"""

import logging
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.order import OrderCreate, OrderInfo, OrderListResponse
from app.services import order_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/orders", tags=["订单"])


@router.post("")
def create_order(
    order_data: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a new order."""
    try:
        order = order_service.create_order(db, current_user.id, order_data)
        data = OrderInfo.model_validate(order)
        return {"code": 200, "message": "下单成功", "data": data.model_dump()}
    except ValueError as e:
        return {"code": 400, "message": str(e), "data": None}


@router.get("")
def get_order_list(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=50),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get paginated order list for the current user."""
    orders, total = order_service.get_order_list(
        db, current_user.id, page=page, page_size=page_size
    )
    order_list = [OrderInfo.model_validate(o).model_dump() for o in orders]
    data = OrderListResponse(
        list=order_list, total=total, page=page, page_size=page_size
    )
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.get("/{order_id}")
def get_order_detail(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get order detail by ID."""
    order = order_service.get_order_by_id(db, current_user.id, order_id)
    if not order:
        return {"code": 404, "message": "订单不存在", "data": None}
    data = OrderInfo.model_validate(order)
    return {"code": 200, "message": "success", "data": data.model_dump()}


@router.put("/{order_id}/pay")
def pay_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Pay for a pending order."""
    try:
        order_service.pay_order(db, current_user.id, order_id)
        return {"code": 200, "message": "支付成功"}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


@router.put("/{order_id}/ship")
def ship_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Mark order as shipped."""
    try:
        order_service.ship_order(db, current_user.id, order_id)
        return {"code": 200, "message": "发货成功"}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


@router.put("/{order_id}/confirm")
def confirm_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Confirm receipt and complete order."""
    try:
        order_service.confirm_order(db, current_user.id, order_id)
        return {"code": 200, "message": "确认收货成功"}
    except ValueError as e:
        return {"code": 400, "message": str(e)}


@router.put("/{order_id}/cancel")
def cancel_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Cancel a pending order."""
    try:
        order_service.cancel_order(db, current_user.id, order_id)
        return {"code": 200, "message": "订单已取消"}
    except ValueError as e:
        return {"code": 400, "message": str(e)}
