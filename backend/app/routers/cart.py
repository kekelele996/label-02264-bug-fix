"""
Cart router: list, add, update, delete, and clear cart items.
"""

import logging

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.cart import CartAdd, CartUpdate, CartItemInfo
from app.services import cart_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/cart", tags=["购物车"])


@router.get("")
def get_cart(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all items in the current user's cart."""
    items = cart_service.get_cart_items(db, current_user.id)
    data = [CartItemInfo.model_validate(item).model_dump() for item in items]
    return {"code": 200, "message": "success", "data": data}


@router.post("")
def add_to_cart(
    cart_data: CartAdd,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Add an item to the cart."""
    try:
        item = cart_service.add_to_cart(
            db, current_user.id, cart_data.flower_id, cart_data.quantity
        )
        data = CartItemInfo.model_validate(item)
        return {"code": 200, "message": "添加成功", "data": data.model_dump()}
    except ValueError as e:
        return {"code": 400, "message": str(e), "data": None}


@router.put("/{cart_item_id}")
def update_cart_item(
    cart_item_id: int,
    cart_data: CartUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update the quantity of a cart item."""
    try:
        item = cart_service.update_cart_item(
            db, current_user.id, cart_item_id, cart_data.quantity
        )
        if not item:
            return {"code": 404, "message": "购物车商品不存在", "data": None}
        data = CartItemInfo.model_validate(item)
        return {"code": 200, "message": "更新成功", "data": data.model_dump()}
    except ValueError as e:
        return {"code": 400, "message": str(e), "data": None}


@router.delete("/clear/all")
def clear_cart(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Clear all items in the cart."""
    cart_service.clear_cart(db, current_user.id)
    return {"code": 200, "message": "购物车已清空"}


@router.delete("/{cart_item_id}")
def delete_cart_item(
    cart_item_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Delete a single item from the cart."""
    success = cart_service.delete_cart_item(db, current_user.id, cart_item_id)
    if not success:
        return {"code": 404, "message": "购物车商品不存在"}
    return {"code": 200, "message": "删除成功"}
