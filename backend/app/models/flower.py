"""
Flower database model.
"""

from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Float, Text, Boolean, DateTime

from app.core.database import Base


class Flower(Base):
    __tablename__ = "flowers"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    price = Column(Float, nullable=False)
    original_price = Column(Float, nullable=True)
    category = Column(String(50), nullable=False, index=True)
    image = Column(String(500), nullable=True, default="")
    images = Column(Text, nullable=True, default="")  # JSON array of image URLs
    description = Column(Text, nullable=True, default="")
    detail = Column(Text, nullable=True, default="")
    stock = Column(Integer, nullable=False, default=0)
    sales = Column(Integer, nullable=False, default=0)
    is_hot = Column(Boolean, default=False, nullable=False)
    is_new = Column(Boolean, default=False, nullable=False)
    is_recommend = Column(Boolean, default=False, nullable=False)
    status = Column(Integer, default=1, nullable=False)  # 1=on sale, 0=off sale
    created_at = Column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
