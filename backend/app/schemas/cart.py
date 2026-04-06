"""
Cart Pydantic schemas for request validation and response serialization.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.flower import FlowerInfo


class CartAdd(BaseModel):
    """Schema for adding item to cart."""

    flower_id: int = Field(..., description="鲜花ID")
    quantity: int = Field(default=1, ge=1, description="数量")


class CartUpdate(BaseModel):
    """Schema for updating cart item quantity."""

    quantity: int = Field(..., ge=1, description="数量")


class CartItemInfo(BaseModel):
    """Schema for cart item in responses."""

    id: int
    user_id: int
    flower_id: int
    quantity: int
    flower: Optional[FlowerInfo] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
