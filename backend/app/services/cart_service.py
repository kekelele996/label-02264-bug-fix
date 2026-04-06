"""
Cart service: handles shopping cart CRUD operations.
"""

import logging
from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.cart import CartItem
from app.models.flower import Flower

logger = logging.getLogger(__name__)


def get_cart_items(db: Session, user_id: int) -> List[CartItem]:
    """Get all cart items for a user with flower details."""
    return (
        db.query(CartItem)
        .filter(CartItem.user_id == user_id)
        .order_by(CartItem.created_at.desc())
        .all()
    )


def add_to_cart(db: Session, user_id: int, flower_id: int, quantity: int) -> CartItem:
    """Add a flower to cart or update quantity if already exists."""
    # Check if flower exists and is available
    flower = db.query(Flower).filter(Flower.id == flower_id, Flower.status == 1).first()
    if not flower:
        raise ValueError("鲜花不存在或已下架")

    if flower.stock < quantity:
        raise ValueError("库存不足")

    # Check if item already in cart
    existing = (
        db.query(CartItem)
        .filter(CartItem.user_id == user_id, CartItem.flower_id == flower_id)
        .first()
    )

    if existing:
        existing.quantity += quantity
        if existing.quantity > flower.stock:
            raise ValueError("超出库存数量")
        db.commit()
        db.refresh(existing)
        logger.info("Cart item updated: user=%d, flower=%d, qty=%d", user_id, flower_id, existing.quantity)
        return existing

    cart_item = CartItem(
        user_id=user_id,
        flower_id=flower_id,
        quantity=quantity,
    )
    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)
    logger.info("Cart item added: user=%d, flower=%d, qty=%d", user_id, flower_id, quantity)
    return cart_item


def update_cart_item(db: Session, user_id: int, cart_item_id: int, quantity: int) -> Optional[CartItem]:
    """Update the quantity of a cart item."""
    cart_item = (
        db.query(CartItem)
        .filter(CartItem.id == cart_item_id, CartItem.user_id == user_id)
        .first()
    )
    if not cart_item:
        return None

    # Check stock
    flower = db.query(Flower).filter(Flower.id == cart_item.flower_id).first()
    if flower and quantity > flower.stock:
        raise ValueError("超出库存数量")

    cart_item.quantity = quantity
    db.commit()
    db.refresh(cart_item)
    logger.info("Cart item updated: id=%d, qty=%d", cart_item_id, quantity)
    return cart_item


def delete_cart_item(db: Session, user_id: int, cart_item_id: int) -> bool:
    """Delete a cart item."""
    cart_item = (
        db.query(CartItem)
        .filter(CartItem.id == cart_item_id, CartItem.user_id == user_id)
        .first()
    )
    if not cart_item:
        return False

    db.delete(cart_item)
    db.commit()
    logger.info("Cart item deleted: id=%d, user=%d", cart_item_id, user_id)
    return True


def clear_cart(db: Session, user_id: int) -> int:
    """Clear all cart items for a user. Returns the number of items deleted."""
    count = db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
    logger.info("Cart cleared: user=%d, deleted=%d", user_id, count)
    return count
