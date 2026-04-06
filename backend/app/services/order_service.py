"""
Order service: handles order creation, listing, detail, and cancellation.
"""

import logging
from typing import List, Optional, Tuple

from sqlalchemy.orm import Session

from app.models.order import Order, OrderItem, generate_order_no
from app.models.flower import Flower
from app.models.cart import CartItem
from app.schemas.order import OrderCreate

logger = logging.getLogger(__name__)


def create_order(db: Session, user_id: int, order_data: OrderCreate) -> Order:
    """Create a new order from the provided items."""
    order_no = generate_order_no()
    total_amount = 0.0
    order_items = []

    for item in order_data.items:
        flower = db.query(Flower).filter(Flower.id == item.flower_id, Flower.status == 1).first()
        if not flower:
            raise ValueError(f"鲜花(ID={item.flower_id})不存在或已下架")
        if flower.stock < item.quantity:
            raise ValueError(f"「{flower.name}」库存不足，当前库存：{flower.stock}")

        subtotal = round(flower.price * item.quantity, 2)
        total_amount += subtotal

        order_items.append(
            OrderItem(
                flower_id=flower.id,
                flower_name=flower.name,
                flower_image=flower.image or "",
                price=flower.price,
                quantity=item.quantity,
                subtotal=subtotal,
            )
        )

        # Deduct stock and increase sales
        flower.stock -= item.quantity
        flower.sales += item.quantity

    total_amount = round(total_amount, 2)

    order = Order(
        order_no=order_no,
        user_id=user_id,
        total_amount=total_amount,
        status=0,
        receiver_name=order_data.receiver_name,
        receiver_phone=order_data.receiver_phone,
        receiver_address=order_data.receiver_address,
        remark=order_data.remark or "",
    )
    order.items = order_items

    db.add(order)

    # Clear cart items for ordered flowers
    flower_ids = [item.flower_id for item in order_data.items]
    db.query(CartItem).filter(
        CartItem.user_id == user_id,
        CartItem.flower_id.in_(flower_ids),
    ).delete(synchronize_session=False)

    db.commit()
    db.refresh(order)

    logger.info(
        "Order created: order_no=%s, user=%d, amount=%.2f, items=%d",
        order_no, user_id, total_amount, len(order_items),
    )
    return order


def get_all_orders(
    db: Session,
    page: int = 1,
    page_size: int = 10,
    status: Optional[int] = None,
) -> Tuple[List[Order], int]:
    """Get all orders (admin)."""
    query = db.query(Order)
    if status is not None:
        query = query.filter(Order.status == status)
    total = query.count()
    orders = (
        query.order_by(Order.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return orders, total


def get_order_list(
    db: Session, user_id: int, page: int = 1, page_size: int = 10
) -> Tuple[List[Order], int]:
    """Get paginated order list for a user."""
    query = db.query(Order).filter(Order.user_id == user_id)
    total = query.count()

    orders = (
        query.order_by(Order.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return orders, total


def get_order_by_id(db: Session, user_id: int, order_id: int) -> Optional[Order]:
    """Get a single order by ID for a specific user."""
    return (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )


def pay_order(db: Session, user_id: int, order_id: int) -> bool:
    """Update order status from pending to paid."""
    order = (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )
    if not order:
        raise ValueError("订单不存在")
    if order.status != 0:
        raise ValueError("订单已支付或已取消")
    order.status = 1
    db.commit()
    logger.info("Order paid: order_no=%s, user=%d", order.order_no, user_id)
    return True


def ship_order_admin(db: Session, order_id: int) -> bool:
    """Admin: Mark order as shipped (paid -> shipped)."""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise ValueError("订单不存在")
    if order.status != 1:
        raise ValueError("只能对已付款订单进行发货")
    order.status = 2
    db.commit()
    logger.info("Order shipped by admin: order_no=%s", order.order_no)
    return True


def ship_order(db: Session, user_id: int, order_id: int) -> bool:
    """Mark order as shipped (paid -> shipped)."""
    order = (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )
    if not order:
        raise ValueError("订单不存在")
    if order.status != 1:
        raise ValueError("只能对已付款订单进行发货")
    order.status = 2
    db.commit()
    logger.info("Order shipped: order_no=%s, user=%d", order.order_no, user_id)
    return True


def confirm_order(db: Session, user_id: int, order_id: int) -> bool:
    """Mark order as completed (shipped -> completed)."""
    order = (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )
    if not order:
        raise ValueError("订单不存在")
    if order.status != 2:
        raise ValueError("只能对已发货订单确认收货")
    order.status = 3
    db.commit()
    logger.info("Order completed: order_no=%s, user=%d", order.order_no, user_id)
    return True


def cancel_order(db: Session, user_id: int, order_id: int) -> bool:
    """Cancel a pending order and restore stock."""
    order = (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )
    if not order:
        raise ValueError("订单不存在")
    if order.status != 0:
        raise ValueError("只能取消待付款的订单")

    # Restore stock
    for item in order.items:
        flower = db.query(Flower).filter(Flower.id == item.flower_id).first()
        if flower:
            flower.stock += item.quantity
            flower.sales = max(0, flower.sales - item.quantity)

    order.status = 4
    db.commit()

    logger.info("Order cancelled: order_no=%s, user=%d", order.order_no, user_id)
    return True
