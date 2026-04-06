"""
Order and OrderItem database models.
"""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


def generate_order_no() -> str:
    """Generate a unique order number."""
    now = datetime.now(timezone.utc)
    return now.strftime("%Y%m%d%H%M%S") + uuid.uuid4().hex[:8].upper()


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    order_no = Column(String(50), unique=True, nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    total_amount = Column(Float, nullable=False, default=0.0)
    status = Column(Integer, default=0, nullable=False)
    # 0=pending, 1=paid, 2=shipped, 3=completed, 4=cancelled
    receiver_name = Column(String(100), nullable=False)
    receiver_phone = Column(String(20), nullable=False)
    receiver_address = Column(String(500), nullable=False)
    remark = Column(Text, nullable=True, default="")
    created_at = Column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    items = relationship("OrderItem", back_populates="order", lazy="joined")


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    flower_id = Column(Integer, ForeignKey("flowers.id"), nullable=False)
    flower_name = Column(String(100), nullable=False)
    flower_image = Column(String(500), nullable=True, default="")
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    subtotal = Column(Float, nullable=False, default=0.0)

    order = relationship("Order", back_populates="items")
    flower = relationship("Flower", lazy="joined")
